"""Учебная система бронирования авиарейсов. Вариант 3."""

from datetime import date


class Пассажир:
    def __init__(
        self, имя: str, фамилия: str, id_документа: str,
        паспорт_до: date | None = None
    ) -> None:
        if not имя.strip() or not фамилия.strip() or not id_документа.strip():
            raise ValueError("Имя, фамилия и ID обязательны.")
        self.имя = имя
        self.фамилия = фамилия
        self.id_документа = id_документа
        self.паспорт_до = паспорт_до


class Рейс:
    _всего = 0

    def __init__(self, код: str, пункт_назначения: str, места: int) -> None:
        if not код or not пункт_назначения or места < 0:
            raise ValueError("Проверьте код, назначение и число мест.")
        self.код = код
        self.пункт_назначения = пункт_назначения
        self._вместимость = места
        self._брони: list[str] = []

    @property
    def доступные_места(self) -> int:
        return self._вместимость - len(self._брони)

    @classmethod
    def всего_бронирований(cls) -> int:
        return cls._всего

    def проверить_документ(self, пассажир: Пассажир) -> None:
        # Для обычного рейса достаточно ID, проверенного при регистрации.
        pass

    def забронировать(self, пассажир: Пассажир) -> None:
        if пассажир.id_документа in self._брони:
            raise ValueError("У пассажира уже есть бронь.")
        if self.доступные_места == 0:
            raise ValueError("Свободных мест нет.")
        self.проверить_документ(пассажир)
        self._брони.append(пассажир.id_документа)
        # Общий счётчик для обоих типов рейса хранит все успешные бронирования.
        Рейс._всего += 1

    def отменить(self, пассажир: Пассажир) -> None:
        if пассажир.id_документа not in self._брони:
            raise ValueError("Бронь не найдена.")
        self._брони.remove(пассажир.id_документа)

    def маршрут(self) -> str:
        return self.пункт_назначения

    def __str__(self) -> str:
        return (f"{self.код} | {self.маршрут()} | "
                f"свободно: {self.доступные_места}")


class ВнутреннийРейс(Рейс):
    def __init__(
        self, код: str, город: str, места: int, аэропорт: str
    ) -> None:
        super().__init__(код, город, места)
        self.место_назначения = аэропорт

    def маршрут(self) -> str:
        return f"{self.пункт_назначения}, {self.место_назначения}"


class МеждународныйРейс(Рейс):
    def __init__(self, код: str, город: str, места: int, страна: str) -> None:
        super().__init__(код, город, места)
        self.страна_назначения = страна

    def проверить_документ(self, пассажир: Пассажир) -> None:
        if пассажир.паспорт_до is None or пассажир.паспорт_до < date.today():
            raise ValueError("Нужен действительный паспорт.")

    def маршрут(self) -> str:
        return f"{self.пункт_назначения}, {self.страна_назначения}"


def main() -> None:
    рейсы: dict[str, Рейс] = {
        "MD101": ВнутреннийРейс("MD101", "Бельцы", 2, "Бельцы-Лядовены"),
        "MD202": МеждународныйРейс("MD202", "Яссы", 1, "Румыния"),
    }
    пассажиры: dict[str, Пассажир] = {}
    while True:
        print("1 — добавить пассажира, 2 — бронь, 3 — отмена, "
              "4 — рейсы, 0 — выход")
        выбор = input().strip()
        try:
            if выбор == "0":
                return
            if выбор == "1":
                имя = input("Имя: ").strip()
                фамилия = input("Фамилия: ").strip()
                номер = input("ID документа: ").strip()
                if номер in пассажиры:
                    raise ValueError("Пассажир с таким ID уже есть.")
                срок = input("Паспорт до (ГГГГ-ММ-ДД или Enter): ").strip()
                дата = date.fromisoformat(срок) if срок else None
                пассажиры[номер] = Пассажир(имя, фамилия, номер, дата)
                print("Пассажир добавлен.")
            elif выбор in ("2", "3"):
                рейс = рейсы[input("Код рейса: ").strip().upper()]
                пассажир = пассажиры[input("ID пассажира: ").strip()]
                if выбор == "2":
                    рейс.забронировать(пассажир)
                    print("Место забронировано.")
                else:
                    рейс.отменить(пассажир)
                    print("Бронирование отменено.")
            elif выбор == "4":
                for рейс in рейсы.values():
                    print(рейс)
                print("Всего сделано бронирований:", Рейс.всего_бронирований())
            else:
                print("Неизвестная команда.")
        except KeyError as error:
            print("Не найден рейс или пассажир:", error.args[0])
        except ValueError as error:
            print("Ошибка:", error)


if __name__ == "__main__":
    try:
        main()
    except EOFError:
        pass
