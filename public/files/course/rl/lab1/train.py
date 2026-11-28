"""Self-play обучение: одна сеть играет обе стороны, опыт идёт в буфер.

ЗАГОТОВКА С ПРОПУСКАМИ. Готово: аргументы командной строки, папка прогона,
лог и итоговый `train_summary.json` — по ним проверяют воспроизводимость.
Пропущено тело цикла по партиям (`self_play`).

Что должно быть в цикле одной партии
------------------------------------
1. env.reset(); obs = env.observation()
2. Пока партия не кончена:
   * legal = env.legal_actions();
   * action = agent.choose_action(obs, legal, eps) — эпсилон на эту партию;
   * next_obs, reward, done = env.step(action);
   * agent.remember(obs, action, reward, next_obs, done);
   * если в буфере уже есть batch_size переходов — agent.update();
   * obs = next_obs.
3. Раз в log_every партий — строка в `train_log.jsonl`: партия, eps, средний
   loss по последнему окну, размер буфера, число обновлений, секунды.

Порядок чтения файлов набора: env.py → network.py → agent.py → train.py →
eval.py. Образец того же цикла на шахматах — `train.py` из пакета семинара 8
(там же видно, зачем нужны warmup, целевая сеть и расписание ε).

Запуск (когда пропуск заполнен):

    python3 train.py --games 3000 --seed 42 --out runs/seed42
"""

from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

import numpy as np

from agent import Agent
from env import TicTacToe
from network import QNet


def eps_at(game: int, games: int, eps_start: float, eps_end: float) -> float:
    """Линейное расписание ε: от eps_start к eps_end за весь прогон.

    Своё расписание можно — тогда объявите его в отчёте (это тот самый
    «один гиперпараметр на выбор», который исследуют в разделе 3).
    """
    frac = min(1.0, game / max(1, games))
    return eps_start + (eps_end - eps_start) * frac


def self_play(agent: Agent, env: TicTacToe, games: int, eps_start: float, eps_end: float,
              warmup: int, log_every: int, log_path: Path) -> dict:
    """Прогнать `games` партий self-play. Возвращает сводку прогона."""
    started = time.time()
    losses: list[float] = []

    with log_path.open("w", encoding="utf-8") as log:
        # TODO: ваш код — цикл по партиям.
        #   for game in range(games):
        #       eps = eps_at(game, games, eps_start, eps_end)
        #       ... партия по шагам (см. шапку файла) ...
        #       обновление агента только после warmup переходов в буфере
        #       раз в log_every партий — строка в log через json.dumps
        raise NotImplementedError("train.py: self_play не написан")

    return {
        "games": games,
        "updates": agent.updates,
        "buffer": len(agent.buffer),
        "seconds": round(time.time() - started, 1),
        "final_loss": round(float(np.mean(losses[-200:])), 5) if losses else None,
    }


def run_training(games: int = 3000, seed: int = 42, hidden: int = 32, lr: float = 1e-3,
                 eps_start: float = 0.3, eps_end: float = 0.01, gamma: float = 1.0,
                 batch_size: int = 64, sync_every: int = 200, capacity: int = 50_000,
                 warmup: int = 500, out_dir: str = "runs", log_every: int = 500) -> dict:
    """Один прогон обучения целиком: сеть, агент, self-play, чекпоинт, сводка."""
    np.random.seed(seed)
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)

    net = QNet(seed=seed, lr=lr, n_hidden=hidden)
    agent = Agent(net, gamma=gamma, batch_size=batch_size, sync_every=sync_every,
                  buffer_capacity=capacity, seed=seed)

    env = TicTacToe(seed=seed)
    summary = self_play(agent, env, games, eps_start, eps_end, warmup, log_every, out / "train_log.jsonl")
    net.save(out / "final.npz")

    summary.update({
        "seed": seed, "hidden": hidden, "lr": lr, "eps": [eps_start, eps_end],
        "gamma": gamma, "batch_size": batch_size, "sync_every": sync_every,
        "capacity": capacity, "warmup": warmup, "out": str(out),
    })
    (out / "train_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    return summary


def main() -> None:
    p = argparse.ArgumentParser(description="Self-play DQN в крестиках-ноликах")
    p.add_argument("--games", type=int, default=3000, help="партий обучения")
    p.add_argument("--seed", type=int, default=42, help="seed прогона (объявить в отчёте)")
    p.add_argument("--hidden", type=int, default=32, help="нейронов в скрытом слое")
    p.add_argument("--lr", type=float, default=1e-3, help="скорость обучения")
    p.add_argument("--eps-start", type=float, default=0.3, help="ε в начале")
    p.add_argument("--eps-end", type=float, default=0.01, help="ε в конце")
    p.add_argument("--out", default="runs", help="папка прогона")
    args = p.parse_args()
    summary = run_training(args.games, args.seed, args.hidden, args.lr,
                           args.eps_start, args.eps_end, out_dir=args.out)
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == "__main__":
    main()
