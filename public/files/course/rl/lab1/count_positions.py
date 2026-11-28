# -*- coding: utf-8 -*-
# Крестики-нолики 3x3: контрольные числа лабораторной 1.
#
# Файл готов, менять его не нужно: это внешняя проверка вашей канонизации.
# Считает по всей игре целиком, без обучения (чистый python3, без numpy):
#
#   достижимых позиций (включая финальные) .... 5478
#   позиций после симметрий D4 .................  765
#   пар «позиция — ход» по нефинальным ......... 16167
#   пар после симметрий D4 ..................... 3307
#
# Как считается пара после симметрий: позиция с помеченной клеткой хода
# (клетка заменяется на «*»), минимум по восьми преобразованиям квадрата.
# Если ваши числа другие — дело в канонизации, а не в теории. Ваша таблица
# после обучения должна занимать около 765 записей.
#
# Запуск:  python3 count_positions.py

X, O, E = "x", "o", "."

LINES = ((0, 1, 2), (3, 4, 5), (6, 7, 8),
         (0, 3, 6), (1, 4, 7), (2, 5, 8),
         (0, 4, 8), (2, 4, 6))


def winner(cells):
    for a, b, c in LINES:
        if cells[a] != E and cells[a] == cells[b] == cells[c]:
            return cells[a]
    return None


def apply(cells, perm):
    return "".join(cells[perm[i]] for i in range(9))


def transforms():
    """Восемь преобразований квадрата как перестановок индексов клеток."""
    perms = []
    for mirrored in (False, True):
        for rot in range(4):
            perm = []
            for i in range(9):
                r, c = divmod(i, 3)
                if mirrored:
                    c = 2 - c
                for _ in range(rot):
                    r, c = c, 2 - r
                perm.append(r * 3 + c)
            perms.append(tuple(perm))
    return perms


PERMS = transforms()


def canonical(cells):
    """Минимальная строка среди восьми симметрий — каноническая форма позиции."""
    return min(apply(cells, p) for p in PERMS)


def canonical_pair(cells, action):
    """Канон пары «позиция + ход»: клетка хода помечается «*»."""
    best = None
    for p in PERMS:
        moved = apply(cells, p)
        cell = p[action]
        code = moved[:cell] + "*" + moved[cell + 1:]
        if best is None or code < best:
            best = code
    return best


def walk():
    """Все достижимые позиции от пустой доски: крестики ходят первыми."""
    seen = set()
    stack = [("." * 9, X)]
    while stack:
        cells, turn = stack.pop()
        if cells in seen:
            continue
        seen.add(cells)
        if winner(cells) or E not in cells:
            continue  # партия кончена
        other = O if turn == X else X
        for i, value in enumerate(cells):
            if value == E:
                stack.append((cells[:i] + turn + cells[i + 1:], other))
    return seen


def main():
    positions = walk()
    final = lambda cells: winner(cells) is not None or E not in cells
    pairs = [(cells, i) for cells in positions if not final(cells)
             for i, value in enumerate(cells) if value == E]

    print("позиций достижимых (включая финальные):", len(positions))
    print("позиций после симметрий D4:           ", len({canonical(c) for c in positions}))
    print("пар «позиция — ход»:                  ", len(pairs))
    print("пар после симметрий D4:               ", len({canonical_pair(c, i) for c, i in pairs}))
    print()
    print("ждём 5478 / 765 / 16167 / 3307; ваша таблица после обучения — около 765 записей")


if __name__ == "__main__":
    main()
