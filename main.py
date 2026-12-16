"""
Напишите консольную программу, которая подберёт сеансы для компании друзей. Храните расписание в списке словарей. Способ ввода и названия полей выберите самостоятельно.

Расписание на сегодня
ID | Название         | Жанр      | Начало | Длительность | Цена билета | Свободных мест
31 | Полярная ночь    | детектив  | 18:00  | 100 мин      | 150 грн     | 3
42 | Орбита           | фантастика| 18:20  | 100 мин      | 140 грн     | 2
57 | Письма домой     | драма     | 17:50  |  90 мин      | 110 грн     | 6
68 | Орбита           | фантастика| 18:30  |  90 мин      | 160 грн     | 5
74 | Ночная смена     | комедия   | 19:00  |  60 мин      | 120 грн     | 4
85 | Потерянный рейс  | детектив  | 18:40  | 100 мин      | 100 грн     | 8
96 | Полярная ночь    | детектив  | 18:15  |  95 мин      | 130 грн     | 4

Требования

1. Покажите всё расписание. По ID открывайте подробности одного сеанса. Для неизвестного ID выведите понятное сообщение. У одного фильма может быть несколько сеансов.

2. Спросите, сколько человек идёт в кино, сколько денег есть у всей компании, к какому времени она придёт и до какого времени должна освободиться. Жанр и фрагмент названия можно пропустить. Регистр и пробелы по краям поисковых строк не влияют на результат. Жанр должен совпадать целиком.

3. Показывайте только сеансы, на которые все успеют, поместятся в зал и смогут купить билеты. Фильм должен целиком помещаться в указанный интервал. Совпадение с any границей допустимо. Для каждого результата выведите ID, название, время окончания и стоимость всех билетов. Сохраните исходный порядок.

4. Если ничего не подошло, сообщите об этом. Разрешите повторять поиск с разными параметрами в одном запуске. После любого поиска все семь сеансов должны оставаться в расписании.

5. Отклоняйте некорректный ввод без завершения программы. Число зрителей - целое от 1 до 100, бюджет - целое от 0 до 100000 грн. Время вводится в формате ЧЧ:ММ в пределах одних суток. Конец интервала должен быть позже начала. Подбор вынесите в функцию, которую можно вызвать без клавиатуры.
"""


Session = dict[str, int | str]

SCHEDULE: list[Session] = [
    {
        "id": 31,
        "name": "Полярная ночь",
        "genre": "детектив",
        "start": "18:00",
        "duration": 100,
        "price": 150,
        "seats": 3
    },
    {
        "id": 42,
        "name": "Орбита",
        "genre": "фантастика",
        "start": "18:20",
        "duration": 100,
        "price": 140,
        "seats": 2
    },
    {
        "id": 57,
        "name": "Письма домой",
        "genre": "драма",
        "start": "17:50",
        "duration": 90,
        "price": 110,
        "seats": 6
    },
    {
        "id": 68,
        "name": "Орбита",
        "genre": "фантастика",
        "start": "18:30",
        "duration": 90,
        "price": 160,
        "seats": 5
    },
    {
        "id": 74,
        "name": "Ночная смена",
        "genre": "комедия",
        "start": "19:00",
        "duration": 60,
        "price": 120,
        "seats": 4
    },
    {
        "id": 85,
        "name": "Потерянный рейс",
        "genre": "детектив",
        "start": "18:40",
        "duration": 100,
        "price": 100,
        "seats": 8
    },
    {
        "id": 96,
        "name": "Полярная ночь",
        "genre": "детектив",
        "start": "18:15",
        "duration": 95,
        "price": 130,
        "seats": 4
    }
]


MENU_TIP: str = """
=== КИНОТЕАТР ===

1. Показать расписание
2. Подробности сеанса
3. Подобрать сеансы
4. Выход
"""


def time_to_minutes(time_value: str) -> int:
    hours, minutes = time_value.split(":")
    return int(hours) * 60 + int(minutes)


def minutes_to_time(minutes: int) -> str:
    hours: int = minutes // 60
    remaining_minutes: int = minutes % 60

    return f"{hours:02}:{remaining_minutes:02}"


def get_int(prompt: str, minimum: int, maximum: int) -> int:
    while True:
        try:
            value: int = int(input(prompt))

            if minimum <= value <= maximum:
                return value

            print(f"Введите число от {minimum} до {maximum}")

        except ValueError:
            print("Некорректное число")


def get_time(prompt: str) -> str:
    while True:
        value: str = input(prompt).strip()

        if (
            len(value) == 5
            and value[2] == ":"
            and value[:2].isdecimal()
            and value[3:].isdecimal()
        ):
            hours: int = int(value[:2])
            minutes: int = int(value[3:])

            if 0 <= hours <= 23 and 0 <= minutes <= 59:
                return value

        print("Время должно быть в формате HH:MM")


def get_time_interval() -> tuple[str, str]:
    arrival_time: str = get_time("Время прихода: ")

    while True:
        departure_time: str = get_time("Время ухода: ")

        if time_to_minutes(departure_time) > time_to_minutes(arrival_time):
            return arrival_time, departure_time

        print("Время ухода должно быть позже времени прихода")


def find_session_by_id(
    schedule: list[Session],
    session_id: int
) -> Session | None:
    for session in schedule:
        if session["id"] == session_id:
            return session

    return None


def format_schedule_row(
    row: dict[str, str],
    widths: dict[str, int]
) -> str:
    return (
        f"{row['id']:<{widths['id']}} | "
        f"{row['name']:<{widths['name']}} | "
        f"{row['genre']:<{widths['genre']}} | "
        f"{row['start']:<{widths['start']}} | "
        f"{row['duration']:<{widths['duration']}} | "
        f"{row['price']:<{widths['price']}} | "
        f"{row['seats']:<{widths['seats']}}"
    )


def show_schedule(schedule: list[Session]) -> None:
    headers: dict[str, str] = {
        "id": "ID",
        "name": "Название",
        "genre": "Жанр",
        "start": "Начало",
        "duration": "Длительность",
        "price": "Цена билета",
        "seats": "Свободных мест"
    }

    rows: list[dict[str, str]] = []

    for session in schedule:
        rows.append({
            "id": str(session["id"]),
            "name": str(session["name"]),
            "genre": str(session["genre"]),
            "start": str(session["start"]),
            "duration": f"{session['duration']} мин",
            "price": f"{session['price']} грн",
            "seats": str(session["seats"])
        })

    widths: dict[str, int] = {
        key: len(value) for key, value in headers.items()
    }

    for row in rows:
        for key, value in row.items():
            widths[key] = max(widths[key], len(value))

    print("\nРасписание на сегодня")
    print(format_schedule_row(headers, widths))
    print("-" * len(format_schedule_row(headers, widths)))

    for row in rows:
        print(format_schedule_row(row, widths))


def show_session_details(schedule: list[Session]) -> None:
    session_id: int = get_int("ID сеанса: ", 1, 1000000)
    session: Session | None = find_session_by_id(schedule, session_id)

    if session is None:
        print("Сеанс с таким ID не найден")
        return

    end_minutes: int = (
        time_to_minutes(str(session["start"]))
        + int(session["duration"])
    )

    print("\nПодробности сеанса")
    print(f"ID: {session['id']}")
    print(f"Название: {session['name']}")
    print(f"Жанр: {session['genre']}")
    print(f"Начало: {session['start']}")
    print(f"Окончание: {minutes_to_time(end_minutes)}")
    print(f"Длительность: {session['duration']} мин")
    print(f"Цена билета: {session['price']} грн")
    print(f"Свободных мест: {session['seats']}")


def select_sessions(
    schedule: list[Session],
    viewers: int,
    budget: int,
    arrival_time: str,
    departure_time: str,
    genre: str = "",
    title: str = ""
) -> list[Session]:
    matches: list[Session] = []

    arrival_minutes: int = time_to_minutes(arrival_time)
    departure_minutes: int = time_to_minutes(departure_time)

    genre_query: str = genre.strip().casefold()
    title_query: str = title.strip().casefold()

    for session in schedule:
        start_minutes: int = time_to_minutes(str(session["start"]))
        end_minutes: int = start_minutes + int(session["duration"])

        people_ok: bool = int(session["seats"]) >= viewers
        budget_ok: bool = int(session["price"]) * viewers <= budget
        start_ok: bool = start_minutes >= arrival_minutes
        end_ok: bool = end_minutes <= departure_minutes

        genre_ok: bool = (
            not genre_query
            or str(session["genre"]).casefold() == genre_query
        )

        name_ok: bool = (
            not title_query
            or title_query in str(session["name"]).casefold()
        )

        if (
            people_ok
            and budget_ok
            and start_ok
            and end_ok
            and genre_ok
            and name_ok
        ):
            matches.append(session)

    return matches


def search_sessions(schedule: list[Session]) -> None:
    viewers: int = get_int("Количество зрителей: ", 1, 100)
    budget: int = get_int("Бюджет компании: ", 0, 100000)

    arrival_time, departure_time = get_time_interval()

    genre: str = input("Жанр (Enter - any): ").strip()
    title: str = input("Фрагмент названия (Enter - any): ").strip()

    matches: list[Session] = select_sessions(
        schedule,
        viewers,
        budget,
        arrival_time,
        departure_time,
        genre,
        title
    )

    if not matches:
        print("Подходящих сеансов нет")
        return

    print("\nПодходящие сеансы:")

    for session in matches:
        end_minutes: int = (
            time_to_minutes(str(session["start"]))
            + int(session["duration"])
        )

        total_price: int = int(session["price"]) * viewers

        print(
            f"ID {session['id']} | "
            f"{session['name']} | "
            f"Окончание {minutes_to_time(end_minutes)} | "
            f"Стоимость {total_price} грн"
        )


def main() -> None:
    show_schedule(SCHEDULE)

    while True:
        print(MENU_TIP)
        choice: str = input("Команда: ").strip()

        match choice:
            case "1": show_schedule(SCHEDULE)
            case "2": show_session_details(SCHEDULE)
            case "3": search_sessions(SCHEDULE)
            case "4": break
            case _: print("Неизвестная команда")


if __name__ == "__main__":
    main()

