"""Оценка обученной сети против случайного оппонента по протоколу курса.

ЗАГОТОВКА С ПРОПУСКАМИ. Готово: аргументы, форма ответа (JSON) и строка
`run_log.jsonl` — по этим полям работу проверяет `check_submission.py`.
Пропущено тело протокола (`evaluate`).

Протокол оценки (менять нельзя — иначе числа несравнимы)
--------------------------------------------------------
* 1 000 партий, seed 1042;
* сторона агента чередуется от партии к партии: чётная партия — агент за X,
  нечётная — за O;
* оппонент ходит равновероятно из свободных клеток;
* агент ходит жадно: ε = 0, при равных Q — первый легальный ход по индексу;
* ничья считается отдельно: win rate — только победы, score rate — победы
  плюс половина ничьих.

Критерий приёмки — win rate не меньше 0,90 на этих 1 000 партиях.

Запуск (когда пропуск заполнен):

    python3 eval.py --ckpt runs/seed42/final.npz --games 1000 --seed 1042
"""

from __future__ import annotations

import argparse
import json
import random
from pathlib import Path

import numpy as np

from env import TicTacToe, O, X
from network import QNet

RUN_LOG = Path("run_log.jsonl")


def evaluate(ckpt: str, games: int = 1000, seed: int = 1042) -> dict:
    """Протокол оценки целиком. Возвращает сводку числами."""
    net = QNet.load(ckpt)
    rng = random.Random(seed)
    wins = draws = losses = 0
    by_side = {X: {"wins": 0, "draws": 0, "losses": 0}, O: {"wins": 0, "draws": 0, "losses": 0}}

    for g in range(games):
        agent_mark = X if g % 2 == 0 else O
        # TODO: ваш код — одна оценочная партия.
        #   env = TicTacToe(); env.reset()
        #   пока партия идёт: если env.player == agent_mark — жадный ход сети
        #   с маской занятых клеток, иначе rng.choice(env.legal_actions())
        #   итог партии: env.winner == agent_mark — победа, env.winner == 0 —
        #   ничья, иначе поражение; счётчики по сторонам — в by_side
        raise NotImplementedError("eval.py: evaluate не написан")

    row = {
        "point_id": f"eval-{Path(ckpt).parent.name}",
        "games": games,
        "seed": seed,
        "opponent": "random",
        "wins": wins,
        "draws": draws,
        "losses": losses,
        "win_rate": round(wins / games, 4),
        "score_rate": round((wins + 0.5 * draws) / games, 4),
        "ckpt": str(ckpt),
        "command": f"python3 eval.py --ckpt {ckpt} --games {games} --seed {seed}",
    }
    with RUN_LOG.open("a", encoding="utf-8") as log:
        log.write(json.dumps(row, ensure_ascii=False) + "\n")

    return {**row, "as_X": by_side[X], "as_O": by_side[O]}


def main() -> None:
    p = argparse.ArgumentParser(description="Оценка сети в крестиках-ноликах")
    p.add_argument("--ckpt", required=True, help="файл весов, например runs/seed42/final.npz")
    p.add_argument("--games", type=int, default=1000, help="партий (протокол курса — 1 000)")
    p.add_argument("--seed", type=int, default=1042, help="seed оценки (протокол курса — 1042)")
    args = p.parse_args()
    print(json.dumps(evaluate(args.ckpt, args.games, args.seed), ensure_ascii=False))


if __name__ == "__main__":
    main()
