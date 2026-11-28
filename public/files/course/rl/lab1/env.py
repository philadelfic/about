"""Среда «крестики-нолики 3 × 3» для лабораторной 1 (сетевой трек).

ЭТОТ ФАЙЛ ГОТОВ И НЕ МЕНЯЕТСЯ: среда общая для всех работ, чтобы числа
у разных студентов были сравнимы. Свой код кладём рядом: network.py,
agent.py, train.py, eval.py.

Контракт
--------
    env = TicTacToe(seed=0)
    obs = env.reset()                      # 9 чисел от лица того, чей ход
    obs, reward, done = env.step(action)   # action — номер свободной клетки 0..8
    env.legal_actions()                    # список свободных клеток
    env.render()                           # доска в консоль

Наблюдение — кортеж из 9 чисел по клеткам 0..8 (по строкам, слева направо и
сверху вниз):

    1  — наш знак,
   -1  — знак противника,
    0  — пусто.

Оно всегда считается от лица игрока, чей сейчас ход. Поэтому одна сеть может
играть обе стороны: «мой знак» — это всегда +1, а не «крестик».

Правила и вознаграждение
------------------------
* Крестики (X) ходят первыми, клетки нумеруются 0..8.
* Победа — три знака в ряд по одной из восьми линий; ничья — доска заполнена.
* Вознаграждение получает тот, кто сделал ход: +1 за победный ход, 0 в
  остальных случаях (ничья и все промежуточные ходы). Проигравший видит
  терминальный ноль: последний ход соперника дал +1 ему, а не нам.
* γ = 1: партия конечна и не длиннее девяти ходов.

Поля партии (для отчёта и оценки)
---------------------------------
    env.board    9 чисел сырой доски: 0 — пусто, 1 — X, 2 — O;
    env.player   чей ход: 1 — X, 2 — O;
    env.done     партия закончена;
    env.winner   1 — победили X, 2 — победили O, 0 — ничья или партия идёт;
    env.moves    сколько ходов сделано.

Демо: python3 env.py            (три партии со случайными ходами)
      python3 env.py --games 10 --seed 1042
"""

from __future__ import annotations

import argparse
import random

LINES = (
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # строки
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # столбцы
    (0, 4, 8), (2, 4, 6),             # диагонали
)

EMPTY = 0
X = 1
O = 2


class TicTacToe:
    """Крестики-нолики 3 × 3. Один экземпляр — одна партия."""

    def __init__(self, seed: int | None = None) -> None:
        self.rng = random.Random(seed)
        self.reset()

    # --- жизнь партии -----------------------------------------------------

    def reset(self) -> tuple[int, ...]:
        """Начать новую партию. Возвращает наблюдение первого хода (X)."""
        self.board: list[int] = [EMPTY] * 9
        self.player: int = X
        self.done: bool = False
        self.winner: int = 0
        self.moves: int = 0
        return self.observation()

    def observation(self) -> tuple[int, ...]:
        """9 чисел от лица игрока, чей сейчас ход."""
        me = self.player
        return tuple(0 if cell == EMPTY else (1 if cell == me else -1) for cell in self.board)

    def legal_actions(self) -> list[int]:
        """Свободные клетки — те, где в наблюдении стоит 0."""
        return [i for i in range(9) if self.board[i] == EMPTY]

    def step(self, action: int) -> tuple[tuple[int, ...], float, bool]:
        """Сделать ход текущей стороной.

        Возвращает (наблюдение, вознаграждение, партия закончена).
        Наблюдение — уже от лица того, кто ходит следующим; после
        терминального хода сторона не меняется, и это наблюдение никуда
        не подставляется (done=True).
        """
        if self.done:
            raise RuntimeError("партия закончена: нужен env.reset()")
        if action not in self.legal_actions():
            raise ValueError(f"клетка {action} занята или вне 0..8; свободны: {self.legal_actions()}")

        me = self.player
        self.board[action] = me
        self.moves += 1

        if self._is_win(me):
            self.done = True
            self.winner = me
            return self.observation(), 1.0, True

        if not self.legal_actions():
            self.done = True
            self.winner = 0
            return self.observation(), 0.0, True

        self.player = O if me == X else X
        return self.observation(), 0.0, False

    # --- вспомогательное --------------------------------------------------

    def _is_win(self, mark: int) -> bool:
        return any(all(self.board[i] == mark for i in line) for line in LINES)

    def result(self) -> str | None:
        """'X', 'O', 'draw' или None, если партия идёт."""
        if not self.done:
            return None
        if self.winner == X:
            return "X"
        if self.winner == O:
            return "O"
        return "draw"

    def render(self) -> None:
        """Напечатать доску. Внутри — знаки X и O, нумерация клеток — отдельно."""
        signs = {EMPTY: ".", X: "X", O: "O"}
        rows = [" ".join(signs[self.board[r * 3 + c]] for c in range(3)) for r in range(3)]
        who = "партия закончена" if self.done else ("ходит X" if self.player == X else "ходит O")
        print("  0 1 2")
        for r, row in enumerate(rows):
            print(f"{r} {row}")
        print(f"  {who}")


def play_random_game(env: TicTacToe, verbose: bool = False) -> str | None:
    """Партия, где обе стороны ходят равновероятно из свободных клеток."""
    env.reset()
    if verbose:
        env.render()
    while not env.done:
        action = env.rng.choice(env.legal_actions())
        _, _, done = env.step(action)
        if verbose:
            env.render()
        if done:
            break
    return env.result()


def main() -> None:
    parser = argparse.ArgumentParser(description="Демо среды: случайные партии")
    parser.add_argument("--games", type=int, default=3, help="сколько партий сыграть")
    parser.add_argument("--seed", type=int, default=1042, help="seed случайных ходов")
    parser.add_argument("--verbose", action="store_true", help="печатать каждый ход")
    args = parser.parse_args()

    env = TicTacToe(seed=args.seed)
    tally: dict[str, int] = {"X": 0, "O": 0, "draw": 0}
    for _ in range(args.games):
        result = play_random_game(env, verbose=args.verbose)
        tally[result] += 1
    print(f"партий: {args.games}, seed {args.seed} — X {tally['X']}, O {tally['O']}, ничьих {tally['draw']}")


if __name__ == "__main__":
    main()
