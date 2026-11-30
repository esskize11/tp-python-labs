"""Проверка, поиск и экспорт контактов."""

import csv
import json
import logging

logger = logging.getLogger("agenda.contacts")
logger.propagate = True

Contact = dict[str, str]
FIELDS = ("имя", "email", "телефон")


def load_agenda() -> list[object]:
    with open("agenda.json", encoding="utf-8-sig") as source:
        records = json.load(source)
    if not isinstance(records, list):
        raise ValueError("Корнем agenda.json должен быть список.")
    logger.info("Прочитано записей: %d", len(records))
    return records


def normalize(record: object) -> Contact:
    if not isinstance(record, dict):
        raise ValueError("Ожидается объект контакта.")
    for field in FIELDS:
        if not isinstance(record.get(field), str):
            raise ValueError("Обязательны текстовые поля имя, телефон, email.")
    name = record["имя"].strip()
    email = record["email"].strip()
    phone = record["телефон"].strip()
    address = email.split("@")
    if not name or len(address) != 2 or len(email.split()) != 1:
        raise ValueError("Пустое имя или некорректный email.")
    local, domain = address
    if not local or "" in domain.split("."):
        raise ValueError("Пустое имя или некорректный email.")

    # Сохраняем плюс в начале, затем добавляем только цифры.
    normalized_phone = "+" if phone.startswith("+") else ""
    for char in phone:
        if "0" <= char <= "9":
            normalized_phone += char
    if normalized_phone in ("", "+"):
        raise ValueError("В телефоне отсутствуют цифры.")
    return {"имя": name, "email": email, "телефон": normalized_phone}


def clean(records: list[object]) -> tuple[list[Contact], int, int]:
    seen: set[str] = set()
    contacts = []
    invalid = 0
    duplicates = 0
    for index, record in enumerate(records, start=1):
        try:
            contact = normalize(record)
        except ValueError as error:
            invalid += 1
            logger.warning("Строка %d пропущена: %s", index, error)
            continue
        key = contact["email"].casefold()
        if key in seen:
            duplicates += 1
            logger.warning("Строка %d: повтор email", index)
            continue
        seen.add(key)
        contacts.append(contact)
    return contacts, duplicates, invalid


def export(contacts: list[Contact]) -> None:
    groups: dict[str, list[Contact]] = {}
    for contact in contacts:
        domain = contact["email"].split("@")[1].casefold()
        if domain not in groups:
            groups[domain] = []
        groups[domain].append(
            {"имя": contact["имя"], "email": contact["email"]}
        )
    with open("agenda_curata.csv", "w", newline="", encoding="utf-8") as out:
        writer = csv.DictWriter(out, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(contacts)
    with open("agenda_domenii.json", "w", encoding="utf-8") as out:
        json.dump(groups, out, ensure_ascii=False, indent=2)
        out.write("\n")
    logger.info("Экспортировано контактов: %d", len(contacts))


def search(contacts: list[Contact], prefix: str, domain: str) -> list[Contact]:
    # При двух критериях контакт должен удовлетворять обоим.
    prefix = prefix.strip().casefold()
    domain = domain.strip().removeprefix("@").casefold()
    matches = []
    for contact in contacts:
        name = contact["имя"].casefold()
        email_domain = contact["email"].split("@")[1].casefold()
        if name.startswith(prefix) and (not domain or email_domain == domain):
            matches.append(contact)
    return matches
