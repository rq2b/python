"""
Напиши на Python консольную симуляцию на поле 10 × 10. Каждая клетка может быть живой (#) или мёртвой (.). Начальную расстановку задай в коде. При запуске программа показывает поле и номер поколения. По нажатию Enter она переходит к следующему поколению, а по команде q завершает работу. Для реализации достаточно списков, циклов, условий и функций. ООП не требуется.
У каждой клетки до восьми соседей, включая соседей по диагонали. Саму клетку при подсчёте пропускай, а всё за пределами поля считай мёртвым. Живая клетка выживает, если рядом с ней две или три живые клетки. При любом другом количестве она погибает. Мёртвая клетка оживает, если у неё ровно три живых соседа. Все клетки меняются одновременно: для каждого решения учитывай состояние поля в начале хода. Расчёт следующего поколения вынеси в функцию next_generation(field).
Проверь программу на четырёх расстановках. Одинокая клетка должна исчезнуть за один ход. Квадрат из четырёх живых клеток должен оставаться неизменным. Три живые клетки, стоящие горизонтально в центре поля, за один ход должны выстроиться вертикально, а за второй: вернуться в исходное положение. И наконец, поставь три живые клетки буквой «Г» в левом верхнем углу: за один ход они должны достроиться до квадрата 2 × 2.
Усложнение: научи программу самостоятельно определять, когда все клетки погибли, поле перестало меняться или расстановка начала повторяться. В последнем случае выведи длину цикла: количество ходов до повторения.
"""

import time


SIZE: int = 10
EMPTY_CELL: str = " "

INITIAL_CELLS: list[tuple[int, int]] = []

PATTERNS_TIP: str = """
- configs -

still lifes
1. Block
2. Beehive
3. Boat
4. Tub

oscillators:
5. Blinker
6. Toad
7. Beacon

spaceship:
8. Glider

methuselahs:
9. R-pentomino
10. Acorn
11. Diehard
"""

MODE_TIP: str = """
- mode -

1. manual (Enter: next iter, q: stop)
2. automatic (Ctrl+C - stop)
"""

# still lifes

BLOCK: list[tuple[int, int]] = [
    (4, 4), (4, 5),
    (5, 4), (5, 5),
]

BEEHIVE: list[tuple[int, int]] = [
    (2, 3), (2, 4),
    (3, 2), (3, 5),
    (4, 3), (4, 4),
]

BOAT: list[tuple[int, int]] = [
    (3, 3), (3, 4),
    (4, 3), (4, 5),
    (5, 4),
]

TUB: list[tuple[int, int]] = [
    (3, 4),
    (4, 3), (4, 5),
    (5, 4),
]

# oscillators

BLINKER: list[tuple[int, int]] = [
    (3, 4),
    (4, 4),
    (5, 4),
]

TOAD: list[tuple[int, int]] = [
    (3, 4), (3, 5), (3, 6),
    (4, 3), (4, 4), (4, 5),
]

BEACON: list[tuple[int, int]] = [
    (3, 3), (3, 4),
    (4, 3), (4, 4),
    (5, 5), (5, 6),
    (6, 5), (6, 6),
]

# spaceship

GLIDER: list[tuple[int, int]] = [
    (3, 4),
    (4, 5),
    (5, 3), (5, 4), (5, 5),
]

# methuselahs

R_PENTOMINO: list[tuple[int, int]] = [
    (3, 4), (3, 5),
    (4, 3), (4, 4),
    (5, 4),
]

ACORN: list[tuple[int, int]] = [
    (2, 2),
    (3, 4),
    (4, 1), (4, 2),
    (4, 5), (4, 6), (4, 7),
]

DIEHARD: list[tuple[int, int]] = [
    (3, 7),
    (4, 1), (4, 2),
    (5, 2),
    (5, 6), (5, 7), (5, 8),
]


def select_pattern() -> list[tuple[int, int]]:
    print(PATTERNS_TIP)

    while True:
        choice: str = input("chosen config: ").strip()

        match choice:
            case "1": return BLOCK
            case "2": return BEEHIVE
            case "3": return BOAT
            case "4": return TUB
            case "5": return BLINKER
            case "6": return TOAD
            case "7": return BEACON
            case "8": return GLIDER
            case "9": return R_PENTOMINO
            case "10": return ACORN
            case "11": return DIEHARD
            case _: print("choose existing config")


def create_field(cells: list[tuple[int, int]]) -> list[list[str]]:
    field: list[list[str]] = [[EMPTY_CELL for _ in range(SIZE)] for _ in range(SIZE)]

    for row, column in cells:
        field[row][column] = "#"

    return field


def count_neighbors(field: list[list[str]], row: int, column: int) -> int:
    count: int = 0

    for row_offset in range(-1, 2):
        for column_offset in range(-1, 2):
            if row_offset == 0 and column_offset == 0:
                continue

            neighbor_row: int = row + row_offset
            neighbor_column: int = column + column_offset

            if 0 <= neighbor_row < SIZE and 0 <= neighbor_column < SIZE:
                if field[neighbor_row][neighbor_column] == "#":
                    count += 1

    return count


def next_generation(field: list[list[str]]) -> list[list[str]]:
    new_field: list[list[str]] = [[EMPTY_CELL for _ in range(SIZE)] for _ in range(SIZE)]

    for row in range(SIZE):
        for column in range(SIZE):
            neighbors: int = count_neighbors(field, row, column)

            if field[row][column] == "#":
                if neighbors in (2, 3):
                    new_field[row][column] = "#"
            elif neighbors == 3:
                new_field[row][column] = "#"

    return new_field


def print_field(field: list[list[str]], generation: int) -> None:
    print(f"\ngen #{generation}")

    for row in field:
        print(EMPTY_CELL.join(row))


def has_living_cells(field: list[list[str]]) -> bool:
    return any("#" in row for row in field)


def get_field_state(field: list[list[str]]) -> tuple[str, ...]:
    return tuple("".join(row) for row in field)


def main() -> None:
    global INITIAL_CELLS

    INITIAL_CELLS = select_pattern()
    field: list[list[str]] = create_field(INITIAL_CELLS)

    print(MODE_TIP)
    mode: str = input("choose mode: ").strip()

    update_interval: float = 0.0

    if mode == "2":
        update_interval = max(
            float(input("choose upd interval (s): ")),
            0.1
        )
    elif mode != "1":
        print("unknown mode")
        return

    generation: int = 0
    cycle_reported: bool = False

    seen: dict[tuple[str, ...], int] = {
        get_field_state(field): generation
    }

    print_field(field, generation)

    try:
        while True:
            if mode == "1":
                command: str = input(
                    "\nEnter: next iter; q: stop "
                ).strip().lower()

                if command == "q":
                    break

                if command:
                    print("command doesn't exist")
                    continue

            else:
                time.sleep(update_interval)

            previous_state: tuple[str, ...] = get_field_state(field)

            field = next_generation(field)
            generation += 1

            print_field(field, generation)

            current_state: tuple[str, ...] = get_field_state(field)

            if not has_living_cells(field):
                print("all cells died")
                break

            if not cycle_reported:
                if current_state == previous_state:
                    print("field stopped changing")
                    cycle_reported = True

                elif current_state in seen:
                    cycle_length: int = generation - seen[current_state]
                    print(f"field layout repeated; cycle length: {cycle_length}")
                    cycle_reported = True

            if current_state not in seen:
                seen[current_state] = generation

    except KeyboardInterrupt:
        print("\nSIGTERM recieved (simulation stopped // Ctrl+C)")


if __name__ == "__main__":
    main()

