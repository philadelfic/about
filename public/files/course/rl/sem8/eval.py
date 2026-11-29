# Оценка против случайного игрока и дуэль --vs (файл 8 из 9, блок 3.2/3.4).
#
# evaluate() -- это и есть число для слайда: win rate против случайного на
# фиксированном seed'е. Нулевая сеть играет жадно (eps=0): при равных Q берётся
# первый легальный ход по индексу, поэтому базовая точка разминки воспроизводима
# от запуска к запуску (Каноническая спецификация, seed и tie-break).

import random

import chess

from agent import greedy_index
from env import ChessEnv, index_to_move, legal_indices


# Одна партия: сеть (жадно, eps=0) против случайных ходов.
# rng -- random.Random(seed) из evaluate(): случайный соперник детерминирован.
# Возвращает 1.0 победа / 0.5 ничья / 0.0 поражение сети.
def play_vs_random(net, agent_color, rng):
    env = ChessEnv()
    env.reset()
    while True:
        if env.board.turn == agent_color:
            idx = greedy_index(net, env.board)
        else:
            idx = int(rng.choice(legal_indices(env.board)))
        _, _, done, info = env.step(index_to_move(env.board, idx))
        if done:
            if info["winner"] is None:
                return 0.5
            return 1.0 if info["winner"] == agent_color else 0.0


# Win rate против случайного: цвета чередуются с каждой партией
# (сеть начинает белыми в чётных партиях). Возвращает сводку.
def evaluate(net, games=100, seed=1042):
    rng = random.Random(seed)
    wins = draws = losses = 0
    score = 0.0
    for i in range(games):
        color = chess.WHITE if i % 2 == 0 else chess.BLACK
        result = play_vs_random(net, color, rng)
        score += result
        if result == 1.0:
            wins += 1
        elif result == 0.5:
            draws += 1
        else:
            losses += 1
    return {
        "games": games,
        "seed": seed,
        "wins": wins,
        "draws": draws,
        "losses": losses,
        "win_rate": wins / games,                                               # чистые победы
        "score_rate": score / games,                                            # ничья = пол-очки
    }


# Дуэль --vs: доброволец у проектора ходит строкой UCI (например e2e4).
# Ходы сети жадные (eps=0). Выход -- «quit» или Ctrl+C.
def evaluate_vs_human(net, human_color=chess.WHITE):
    env = ChessEnv()
    env.reset()
    print("Дуэль: вы ходите строкой UCI (e2e4, g1f3...), выход -- quit")
    print(env.board)
    while True:
        if env.board.turn == human_color:
            raw = input("ваш ход: ").strip().lower()
            if raw in ("quit", "exit", "выход", "q"):
                print("партия прервана")
                return
            try:
                move = chess.Move.from_uci(raw)
            except ValueError:
                print("не понял строку; пример: e2e4")
                continue
            if move not in env.board.legal_moves:
                print("ход нелегальный")
                continue
        else:
            move = index_to_move(env.board, greedy_index(net, env.board))
            print(f"ход сети: {move.uci()}")
        _, _, done, info = env.step(move)
        print(env.board)
        if done:
            if info["winner"] is None:
                print("ничья", f"({info['reason']})")
            elif info["winner"] == human_color:
                print("вы победили", f"({info['reason']})")
            else:
                print("сеть победила", f"({info['reason']})")
            return
