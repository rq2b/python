"""
Создайте консольную программу на Python. Два героя покупают вещи в общей
лавке, продают их и передают друг другу. Используйте словари, списки и
функции. Структуру данных и способ ввода команд выберите сами. Все операции
выполняются в течение одного запуска

У Миры и Яна по 100 монет и пустые инвентари. В лавке 5 зелий по 20 монет, 3
руны по 60 и 2 кристалла по 40. В любой момент можно посмотреть баланс и
вещи каждого героя, цены, остатки лавки и историю операций.

Правила торговли
1. При покупке герой платит полную стоимость, запас лавки уменьшается.
Повторная покупка увеличивает количество уже имеющегося предмета. При
продаже лавка возвращает половину цены каждой единицы и пополняет запас.
Бюджет лавки не ограничен.
2. Передача между разными героями бесплатна. Переданные вещи исчезают у
отправителя и появляются у получателя. Убирайте из инвентаря позиции с
нулевым остатком.
3. Количество — положительное целое число. Если участник или товар
неизвестен, денег или вещей мало, ввод некорректен либо герой передаёт вещь
себе, объясните отказ. Сохраните все данные в прежнем состоянии. В историю
попадают только успешные операции с участниками, товаром, количеством и
суммой сделки.
"""


HEROES: dict[str, dict] = {
    "Мира": {
        "balance": 100,
        "inventory": {}
    },
    "Ян": {
        "balance": 100,
        "inventory": {}
    }
}

SHOP: dict[str, dict] = {
    "Зелье": {
        "price": 20,
        "stock": 5
    },
    "Руна": {
        "price": 60,
        "stock": 3
    },
    "Кристалл": {
        "price": 40,
        "stock": 2
    }
}

HISTORY: list[dict] = []

COMMANDS_TIP: str = """
=== ЛАВКА ===

1. Купить предмет
2. Продать предмет
3. Передать предмет
4. Посмотреть состояние
5. Посмотреть историю
6. Выход
"""


def get_hero(name: str) -> str | None:
    for hero in HEROES:
        if hero.lower() == name.lower():
            return hero

    return None


def get_item(name: str) -> str | None:
    for item in SHOP:
        if item.lower() == name.lower():
            return item

    return None


def get_quantity() -> int | None:
    try:
        quantity: int = int(input("Количество: "))

        if quantity <= 0:
            print("Количество должно быть положительным")
            return None

        return quantity

    except ValueError:
        print("Некорректное количество")
        return None


def buy_item() -> None:
    hero: str | None = get_hero(input("Покупатель: ").strip())
    item: str | None = get_item(input("Предмет: ").strip())

    if hero is None:
        print("Неизвестный участник")
        return

    if item is None:
        print("Неизвестный предмет")
        return

    quantity: int | None = get_quantity()

    if quantity is None:
        return

    price: int = SHOP[item]["price"]
    total: int = price * quantity

    if SHOP[item]["stock"] < quantity:
        print("В лавке недостаточно предметов")
        return

    if HEROES[hero]["balance"] < total:
        print("Недостаточно монет")
        return

    HEROES[hero]["balance"] -= total
    SHOP[item]["stock"] -= quantity

    inventory: dict[str, int] = HEROES[hero]["inventory"]
    inventory[item] = inventory.get(item, 0) + quantity

    HISTORY.append({
        "operation": "Покупка",
        "from": hero,
        "to": "Лавка",
        "item": item,
        "quantity": quantity,
        "amount": total
    })

    print(f"{hero} купил: {item} x{quantity} за {total} монет")


def sell_item() -> None:
    hero: str | None = get_hero(input("Продавец: ").strip())
    item: str | None = get_item(input("Предмет: ").strip())

    if hero is None:
        print("Неизвестный участник")
        return

    if item is None:
        print("Неизвестный предмет")
        return

    quantity: int | None = get_quantity()

    if quantity is None:
        return

    inventory: dict[str, int] = HEROES[hero]["inventory"]

    if inventory.get(item, 0) < quantity:
        print("Недостаточно предметов")
        return

    total: int = SHOP[item]["price"] // 2 * quantity

    inventory[item] -= quantity

    if inventory[item] == 0:
        del inventory[item]

    HEROES[hero]["balance"] += total
    SHOP[item]["stock"] += quantity

    HISTORY.append({
        "operation": "Продажа",
        "from": hero,
        "to": "Лавка",
        "item": item,
        "quantity": quantity,
        "amount": total
    })

    print(f"{hero} продал: {item} x{quantity} за {total} монет")


def transfer_item() -> None:
    sender: str | None = get_hero(input("Отправитель: ").strip())
    receiver: str | None = get_hero(input("Получатель: ").strip())
    item: str | None = get_item(input("Предмет: ").strip())

    if sender is None or receiver is None:
        print("Неизвестный участник")
        return

    if sender == receiver:
        print("Нельзя передать предмет самому себе")
        return

    if item is None:
        print("Неизвестный предмет")
        return

    quantity: int | None = get_quantity()

    if quantity is None:
        return

    sender_inventory: dict[str, int] = HEROES[sender]["inventory"]

    if sender_inventory.get(item, 0) < quantity:
        print("Недостаточно предметов")
        return

    receiver_inventory: dict[str, int] = HEROES[receiver]["inventory"]

    sender_inventory[item] -= quantity

    if sender_inventory[item] == 0:
        del sender_inventory[item]

    receiver_inventory[item] = receiver_inventory.get(item, 0) + quantity

    HISTORY.append({
        "operation": "Передача",
        "from": sender,
        "to": receiver,
        "item": item,
        "quantity": quantity,
        "amount": 0
    })

    print(f"{sender} передал {receiver}: {item} x{quantity}")


def show_state() -> None:
    print("\n=== СОСТОЯНИЕ ГЕРОЕВ ===")

    for hero, data in HEROES.items():
        print(f"\n{hero}")
        print(f"Баланс: {data['balance']} монет")
        print("Инвентарь:")

        if data["inventory"]:
            for item, quantity in data["inventory"].items():
                print(f"  {item}: {quantity}")
        else:
            print("  Пусто")

    print("\n=== ЛАВКА ===")

    for item, data in SHOP.items():
        print(
            f"{item}: цена {data['price']}, "
            f"остаток {data['stock']}"
        )


def show_history() -> None:
    print("\n=== ИСТОРИЯ ОПЕРАЦИЙ ===")

    if not HISTORY:
        print("Операций пока нет")
        return

    for index, operation in enumerate(HISTORY, start=1):
        print(
            f"{index}. {operation['operation']}: "
            f"{operation['from']} -> {operation['to']}, "
            f"{operation['item']} x{operation['quantity']}, "
            f"{operation['amount']} монет"
        )


def main() -> None:
    while True:
        print(COMMANDS_TIP)
        choice: str = input("Команда: ").strip()

        match choice:
            case "1": buy_item()
            case "2": sell_item()
            case "3": transfer_item()
            case "4": show_state()
            case "5": show_history()
            case "6": break
            case _: print("Неизвестная команда")


if __name__ == "__main__":
    main()

