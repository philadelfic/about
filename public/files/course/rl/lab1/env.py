# -*- coding: utf-8 -*-
# Крестики-нолики 3x3: среда лабораторной работы 1 (сетевой трек).
#
# Единственный готовый файл каркаса: доска, шаг, отрисовка, проверка победы и ничьей.
# Остальные файлы (network.py, agent.py, train.py, eval.py, report.md) вы пишете сами.
# Полное задание — в ТЗ «Лабораторная работа 1 — сетевой трек» (приложено к каркасу).
#
# Контракт среды:
#
#     env = TicTacToeEnv()
#     obs = env.reset()                  # наблюдение: кортеж из 9 чисел
#     obs, reward, done = env.step(a)    # a -- номер клетки 0..8 из legal_actions()
#     env.legal_actions()                # список свободных клеток
#     env.render()                       # печать доски
#
# Наблюдение всегда ОТ ЛИЦА игрока, который должен ходить:
#     0 -- клетка пуста, 1 -- наш знак, -1 -- знак противника.
# После каждого шага сторона хода меняется, и наблюдение снова от лица нового
# ходящего -- одна и та же сеть может играть обе стороны.
#
# Вознаграждение достаётся тому, кто сделал текущий ход:
#     +1 -- этот ход выиграл партию; 0 -- ничья или партия продолжается.
# Поражение агент видит как терминальный ноль: соперник получил своё +1.
#
# Демо-партия со случайными ходами:  python env.py

import random

WIN_LINES = (
    (0, 1, 2), (3, 4, 5), (6, 7, 8),                                            # строки
    (0, 3, 6), (1, 4, 7), (2, 5, 8),                                            # столбцы
    (0, 4, 8), (2, 4, 6),                                                       # диагонали
)


# Доска 3x3. Крестики ходят первыми, стороны меняются после каждого шага.
class TicTacToeEnv:
    def __init__(self):
        self.board = None                                                       # 0 пусто, 1 крестики, -1 нолики (абсолютные стороны)
        self.turn = 1                                                           # чей ход: 1 крестики, -1 нолики
        self.done = True
        self.reset()

    # Новая партия. Возвращает наблюдение от лица ходящего (крестиков).
    def reset(self):
        self.board = [0] * 9
        self.turn = 1
        self.done = False
        return self._obs()

    # Свободные клетки -- допустимые действия для текущего ходящего.
    def legal_actions(self):
        if self.done:
            return []
        return [i for i, v in enumerate(self.board) if v == 0]

    # Ход текущей стороны. Возвращает (наблюдение, вознаграждение, конец).
    # Вознаграждение относится к стороне, которая сделала этот ход:
    # +1 -- ход выиграл партию, 0 -- ничья или партия продолжается.
    def step(self, action):
        if self.done:
            raise RuntimeError("партия окончена: вызовите reset()")
        if action not in range(9) or self.board[action] != 0:
            raise ValueError(f"недопустимый ход: {action}")
        self.board[action] = self.turn
        won = any(
            all(self.board[i] == self.turn for i in line) for line in WIN_LINES
        )
        reward = 1.0 if won else 0.0
        self.done = won or all(v != 0 for v in self.board)
        self.turn = -self.turn
        return self._obs(), reward, self.done

    # Наблюдение от лица того, чей ход: наш знак -- 1, знак противника -- -1.
    def _obs(self):
        return tuple(v * self.turn for v in self.board)

    # Печать доски: X -- крестики, O -- нолики, номер -- свободная клетка.
    def render(self):
        marks = {1: "X", -1: "O", 0: "."}
        cells = [marks[v] if v else str(i) for i, v in enumerate(self.board)]
        print()
        for r in range(0, 9, 3):
            print(" " + " ".join(cells[r:r + 3]))
        if self.done:
            print(" партия окончена")
        else:
            print(" ход: " + ("X" if self.turn == 1 else "O"))


if __name__ == "__main__":
    # Демо: одна партия со случайными ходами обеих сторон.
    random.seed(0)
    env = TicTacToeEnv()
    env.render()
    reward, done = 0.0, False
    while not done:
        action = random.choice(env.legal_actions())
        _, reward, done = env.step(action)
        env.render()
    print("итог:", "победа последней ходившей стороны" if reward else "ничья")
