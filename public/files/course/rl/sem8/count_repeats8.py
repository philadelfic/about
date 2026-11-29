# Счётчик повторов позиций -- эксперимент «без сети никак» (план v2.1, метка (г)).
#
# Идея: TD-обновлению таблицы нужен повтор пары (позиция, ход). Скрипт играет K
# партий случайными ходами и считает, сколько позиций (доска + чей ход) встретилось
# и сколько из них ПОВТОРИЛИСЬ; то же -- для пар (позиция, ход). Ожидание: в шахматах
# повторов почти нет -- таблице нечему учиться, без аппроксимации никак.
#
# Запуск (python-chess достаточно, torch не нужен):
#   из корня pack:  python count_repeats8.py --games 50 --seed 1042
#   в репозитории:  python tools/count_repeats8.py --games 50 --seed 1042
# Пишет reports/repeats_<games>games.json рядом со скриптом и печатает сводку.

import argparse
import json
import random
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
# Отчёт всегда в reports/ рядом со скриптом: в репозитории это tools/reports/,
# в pack -- reports/ самой папки pack (там скрипт лежит рядом с chess_rl/).
# Правка 23.11.2026 (mai-experimenter): было REPORTS = HERE/"tools"/"reports" в
# ветке репозитория -- несуществующий tools/tools/reports; смок проходил только в pack.
REPORTS = HERE / "reports"
MAX_PLIES = 400                                                                 # страховка: случайная партия может тянуть; уникальность от этого не меняется


def main():
    import chess

    parser = argparse.ArgumentParser(description="счётчик повторов позиций в случайных партиях")
    parser.add_argument("--games", type=int, default=50)
    parser.add_argument("--seed", type=int, default=1042)
    parser.add_argument("--out", default=None)
    args = parser.parse_args()

    rng = random.Random(args.seed)
    positions = {}                                                              # (board_fen доски, чей ход) -> список глубин (полуход)
    pairs = {}                                                                  # (board_fen доски, чей ход, ход uci) -> список глубин
    plies_total = 0
    ends = Counter()
    for _ in range(args.games):
        board = chess.Board()
        for ply in range(MAX_PLIES):
            key = (board.board_fen(), "w" if board.turn == chess.WHITE else "b")
            legal = list(board.legal_moves)
            positions.setdefault(key, []).append(ply)
            for mv in legal:                                                    # таблица Q хранит пары (позиция, ход): все легальные
                pairs.setdefault(key + (mv.uci(),), []).append(ply)
            if board.is_game_over():
                break
            board.push(rng.choice(legal))
            plies_total += 1
        ends["мат" if board.is_checkmate() else
             ("пат" if board.is_stalemate() else
              ("правила шахмат" if board.is_game_over() else "лимит %d полуходов" % MAX_PLIES))] += 1

    # (всего лишних повторов, разбивка по глубине: дебют 1-19 / ранняя 20-39 / далее).
    def repeats_by_depth(book):
        extra = 0
        buckets = Counter()
        for depths in book.values():
            for depth in depths[1:]:                                            # первое посещение не повтор
                extra += 1
                buckets["1-19" if depth < 20 else ("20-39" if depth < 40 else "40+")] += 1
        return extra, dict(buckets)

    rep_positions, pos_buckets = repeats_by_depth(positions)
    rep_pairs, pair_buckets = repeats_by_depth(pairs)
    summary = {
        "games": args.games,
        "seed": args.seed,
        "plies_total": plies_total,
        "positions_seen": sum(len(v) for v in positions.values()),
        "positions_unique": len(positions),
        "positions_repeated_extra": rep_positions,
        "positions_repeats_by_depth": pos_buckets,
        "pairs_seen": sum(len(v) for v in pairs.values()),
        "pairs_unique": len(pairs),
        "pairs_repeated_extra": rep_pairs,
        "pairs_repeats_by_depth": pair_buckets,
        "max_repeat_position": max(len(v) for v in positions.values()),
        "max_repeat_pair": max(len(v) for v in pairs.values()),
        "ends": dict(ends),
    }
    out = Path(args.out) if args.out else REPORTS / f"repeats_{args.games}games.json"
    REPORTS.mkdir(exist_ok=True)
    out.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    print(f"записано: {out}")


if __name__ == "__main__":
    main()
