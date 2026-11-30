"""Контактная книга с общим журналом событий."""

import argparse
import json
import logging
import sys

from contacts import Contact, clean, export, load_agenda, search

logger = logging.getLogger("agenda")


def show(contacts: list[Contact]) -> None:
    for c in contacts:
        print(f"{c['имя']} | {c['email']} | {c['телефон']}")


def process(prefix: str, domain: str) -> None:
    records = load_agenda()
    contacts, duplicates, invalid = clean(records)
    export(contacts)
    print(f"Исходных: {len(records)}. Удалено: {invalid + duplicates} "
          f"(дубликаты: {duplicates}, недопустимые: {invalid}).")
    print("Первые пять по имени:")
    show(sorted(contacts, key=lambda c: c["имя"].casefold())[:5])
    if prefix or domain:
        matches = search(contacts, prefix, domain)
        print("Найдено:", len(matches))
        show(matches)


def arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Очистка и поиск контактов")
    parser.add_argument("--prefix", default="", help="начало имени")
    parser.add_argument("--domain", default="", help="домен email")
    return parser.parse_args()


def main() -> int:
    args = arguments()
    logging.basicConfig(
        filename="app.log", encoding="utf-8", level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s %(message)s",
    )
    logger.info("Запуск программы")
    try:
        process(args.prefix, args.domain)
    except FileNotFoundError:
        reason = "Файл agenda.json отсутствует."
    except json.JSONDecodeError as error:
        reason = f"Ошибка JSON в строке {error.lineno}."
    except (ValueError, OSError) as error:
        reason = str(error)
    else:
        logger.info("Обработка завершена успешно")
        return 0
    finally:
        logger.info("Попытка обработки завершена")
    logger.error("%s", reason)
    print(reason, file=sys.stderr)
    return 1


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except OSError as error:
        raise SystemExit(f"Ошибка записи журнала: {error}")
