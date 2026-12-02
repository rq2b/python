"""
Напишите консольный терминал организатора турнира. Игроки встают в очередь. На
матч уходят первые четыре человека. Иногда организатор ошибается и должен
отменить сборку. Программа должна помнить, кому и в каком порядке вернуть
места.

Команды
join ник — добавить игрока в конец очереди. Ник — одно слово. Reyna и reyna
обозначают одного игрока. При выводе сохраняйте написание, с которым он
записался. Игрок из очереди или последней отменяемой четверки не может
записаться повторно.
leave ник — удалить игрока из очереди, сохранив порядок остальных. Если его нет в
очереди, сообщить об этом. Команда действует только на ожидающих.
queue — вывести очередь с номерами от 1. Если очередь пуста, сообщить об этом.
match — собрать первых четырех игроков и показать состав. Если игроков меньше,
вывести, сколько не хватает. При отказе сохраняются и очередь, и возможность
отменить предыдущий матч.
cancel — вернуть последнюю успешно собранную четверку в начало очереди в
исходном порядке. Каждый матч можно отменить один раз. Очередной успешный
match означает, что предыдущий уже стартовал: отменить можно только новый.
После его отмены более ранний матч остается начавшимся.
exit — завершить программу. При неизвестной команде или пропущенном нике
вывести подсказку и продолжить работу.

Проверка перед сдачей
Запишите A, B, C, D, E. Соберите матч, добавьте F и попробуйте собрать еще один
матч. Программа должна сообщить, что не хватает двоих. Отмените матч. Теперь
очередь: A, B, C, D, E, F. Повторный cancel сохраняет этот порядок.
Проверьте также пустую очередь, повтор ника в другом регистре и два подряд
успешных матча. Подготовьте собственный сценарий, который выявляет ошибку в
порядке игроков.

Для тех, кто закончит раньше
Добавьте команду wait ник. Она показывает, в какую по счету четверку попадет
игрок при текущем порядке и скольких людей не хватает для ее сборки. Проверьте
места 4, 5 и 8, затем повторите расчет после отмены матча.
"""

COMMANDS_TIP: str = """
1. Добавить игрока
2. Удалить игрока
3. Показать очередь
4. Собрать матч
5. Отменить матч
6. Показать ожидание
0. Выход
"""

queue: list[str] = []
last_match: list[str] = []


def get_nickname() -> str:
    nickname: str = input("Введите никнейм: ").strip()

    if not nickname or len(nickname.split()) != 1:
        print("Никнейм должен состоять из одного слова")
        
        return ""

    return nickname


def join_queue() -> None:
    nickname: str = get_nickname()

    if not nickname:
        return

    for player in queue + last_match:
        if player.lower() == nickname.lower():
            print("Этот игрок уже зарегистрирован")
            return

    queue.append(nickname)
    print(f"{nickname} добавлен в очередь")


def leave_queue() -> None:
    nickname: str = get_nickname()

    if not nickname:
        return

    for player in queue:
        if player.lower() == nickname.lower():
            queue.remove(player)
            print(f"{player} удален из очереди")
            return

    print("Игрок не был найден в очереди")


def show_queue() -> None:
    if not queue:
        print("Очередь пуста")
        return

    for index, player in enumerate(queue, start=1):
        print(f"{index}: {player}")


def make_match() -> None:
    global last_match

    if len(queue) < 4:
        print(f"Игроков не хватает: {4 - len(queue)}")
        return

    last_match = []

    for _ in range(4):
        last_match.append(queue.pop(0))

    print("Состав матча:")

    for index, player in enumerate(last_match, start=1):
        print(f"{index}: {player}")


def cancel_match() -> None:
    if not last_match:
        print("Нет матча, который можно отменить")
        return

    queue[0:0] = last_match
    last_match.clear()

    print("Матч отменен; Игроки возвращены в очередь")


def show_wait() -> None:
    nickname: str = get_nickname()

    if not nickname:
        return

    for index, player in enumerate(queue):
        if player.lower() == nickname.lower():
            match_number: int = index // 4 + 1
            missing: int = max(0, match_number * 4 - len(queue))

            print(f"Игрок: {player}")
            print(f"Номер матча: {match_number}")
            print(f"Отсутствует: {missing}")
            return

    print("Игрок не был найден в очереди")


def main() -> None:
    while True:
        print(COMMANDS_TIP)
        command: str = input("Введите номер команды: ").strip()

        match command:
            case "1": join_queue()
            case "2": leave_queue()
            case "3": show_queue()
            case "4": make_match()
            case "5": cancel_match()
            case "6": show_wait()
            case "0":
                print("Выход")
                break
            case _: print("Команды не существует (введите число 0 - 6)")


if __name__ == "__main__":
    main()

