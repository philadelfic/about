# chess_rl -- CLI учебного DQN на шахматах (файл 7 из 9, команды занятия).
#
# python chess_rl.py --train --episodes 1000   демо пары: 1000 партий self-play
# python chess_rl.py --eval                    нулевая сеть против случайного, 100 партий
# python chess_rl.py --eval --checkpoint runs/checkpoint_01000.pt --games 1000
# python chess_rl.py --vs                      дуэль против обученного чекпоинта
# python chess_rl.py --export                  чекпоинт -> weights.bin (float32, LE)
# python chess_rl.py --selftest                проверка среды/сети/буфера/экспорта
#
# SEED-ПРАВИЛО (Каноническая спецификация; открытый вопрос 3 плана, закрыт):
#   TRAIN_SEED = 42   -- seed демо-прогона обучения и всех обучающих прогонов;
#   EVAL_SEED  = 1042 -- seed оценки против случайного (преемственность с семинаром 7:
#                        там оценка шла с сидом SEED + 1000 = 1042).
# Tie-break при равных Q -- первый легальный ход по индексу (np.argmax),
# поэтому необученная (нулевая) сеть играет детерминированно.

import argparse
import os
import sys

import chess
import torch

# seed'ы зафиксированы числом ДО занятия (метка плана «нужно зафиксировать»)
TRAIN_SEED = 42
EVAL_SEED = 1042
DEFAULT_RUN_DIR = "runs"
DEFAULT_CHECKPOINT = os.path.join(DEFAULT_RUN_DIR, "checkpoint_last.pt")

IMPORTS_OK = True
try:
    from agent import DQNAgent, greedy_index
    from env import (N_ACTIONS, ChessEnv, index_to_move, legal_indices,
                     legal_mask, move_to_index, observation)
    from eval import evaluate, evaluate_vs_human
    from export_weights import export, read_weights
    from network import ChessNet, count_parameters, zero_weights
    from replay import ReplayBuffer
    from train import train
except ImportError as exc:                                                      # без python-chess или torch чтение инструкций в README
    IMPORTS_OK = False
    IMPORT_ERROR = exc


# Быстрая проверка: у всех должна печататься строка «ok» (блок 1 плана).
def cmd_selftest():
    assert IMPORTS_OK, f"не импортировалось: {IMPORT_ERROR}; см. README (pip install torch chess)"
    import numpy as np

    # 1. среда: стартовая позиция -- 20 легальных ходов (проверка руками из плана)
    env = ChessEnv()
    obs = env.reset()
    mask = legal_mask(env.board)
    assert obs.shape == (14, 8, 8), f"наблюдение {obs.shape}, а не (14, 8, 8)"
    assert int(mask.sum()) == 20, f"легальных ходов в стартовой {int(mask.sum())}, а не 20"
    print(f"[1] стартовая позиция: легальных ходов {int(mask.sum())}, наблюдение (14, 8, 8)")

    # 2. кодировка хода: каждый легальный ход -> индекс -> тот же ход
    positions = [chess.Board()]
    board = chess.Board()
    for mv in ("e2e4", "e7e5", "g1f3", "b8c6", "f1b5"):                         # национальный дебют
        board.push(chess.Move.from_uci(mv))
    positions.append(board.copy())
    # взятие на проходе: чёрная пешка на d4 может взять e3 (поле e3 в FEN)
    positions.append(chess.Board(
        "rnbqkbnr/ppp1pppp/8/8/3pP3/8/PPPP1PPP/RNBQKBNR b KQkq e3 0 3"))
    positions.append(chess.Board("2k5/4P3/8/8/8/8/8/2K5 w - - 0 1"))            # превращения
    total = 0
    for pos in positions:
        for mv in pos.legal_moves:
            idx = move_to_index(pos, mv)
            back = index_to_move(pos, idx)
            assert back == mv, f"roundtrip сломался: {mv.uci()} -> {idx} -> {back}"
            total += 1
    print(f"[2] кодировка 4672 = 64x73: roundtrip {total} легальных ходов (вкл. "
          f"взятие на проходе и превращения)")

    # 3. нулевая сеть: все Q равны -> первый легальный ход, детерминизм
    net = ChessNet()
    zero_weights(net)
    with torch.no_grad():
        q = net(torch.from_numpy(observation(env.board)).unsqueeze(0))[0]
    assert q.shape[0] == N_ACTIONS and bool(torch.all(q == q[0])), "нулевая сеть не ровная"
    first_legal = int(np.flatnonzero(mask)[0])
    assert greedy_index(net, env.board) == first_legal, "tie-break не первый легальный"
    assert greedy_index(net, env.board) == greedy_index(net, env.board)
    print(f"[3] нулевая сеть: {N_ACTIONS} выходов, argmax = первый легальный "
          f"(индекс {first_legal}), детерминированна")

    # 4. ring buffer: старые шаги перезаписываются
    buf = ReplayBuffer(capacity=128)
    fake = np.zeros((14, 8, 8), dtype=np.float32)
    for i in range(200):
        buf.add(fake, i, 0.0, fake, np.array([0, 1]), False)
    assert buf.size == 128 and buf.actions[0] == 128, "кольцо не перезаписывает"
    print("[4] replay: кольцо 128 шагов, перезапись работает")

    # 5. один шаг learn: loss >= 0, синхронизация целевой сети
    agent = DQNAgent(seed=1)
    agent.buffer = ReplayBuffer(capacity=2000)
    for _ in range(1500):
        agent.buffer.add(fake, 0, 0.5, fake, np.arange(20), False)
    loss = agent.learn()
    assert loss is not None and loss >= 0.0, f"learn вернул {loss}"
    agent.sync_target()
    same = all(torch.equal(a, b) for a, b in
               zip(agent.net.parameters(), agent.target.parameters()))
    assert same, "целевая сеть не синхронизировалась"
    print(f"[5] learn: loss {loss:.4f}; целевая сеть синхронизируется")

    # 6. экспорт weights.bin и обратное чтение
    path = os.path.join("selftest_weights.bin")
    n = export(net, path)
    back = read_weights(path)
    for name, arr in back.items():
        ref = dict(net.named_parameters())[name].detach().numpy()
        assert np.array_equal(arr, ref), f"экспорт {name} не совпал"
    os.remove(path)
    print(f"[6] экспорт weights.bin: {n} значений float32 LE, roundtrip совпал")

    # 7. случайная партия без сети: ранний выход гарантирует завершение
    rng = np.random.default_rng(0)
    env.reset()
    steps = 0
    while True:
        idx = int(rng.choice(legal_indices(env.board)))
        _, _, done, info = env.step(index_to_move(env.board, idx))
        steps += 1
        if done:
            break
    print(f"[7] случайная партия завершилась за {steps} полуходов "
          f"({info['reason']})")

    print(f"параметров в ChessNet: {count_parameters(ChessNet())}")
    print("ok")


def cmd_train(args):
    assert IMPORTS_OK, f"не импортировалось: {IMPORT_ERROR}; см. README"
    csv_path = args.csv or os.path.join(args.dir, "train_log.csv")
    resume_from = args.resume
    if resume_from and not os.path.exists(resume_from):
        print(f"чекпоинт для продолжения не найден: {resume_from}")
        raise SystemExit(1)
    print(f"обучение: {args.episodes} партий, seed {args.seed}, "
          f"чекпоинты в {args.dir}, лог в {csv_path}")
    train(episodes=args.episodes, seed=args.seed, out_dir=args.dir,
          csv_path=csv_path, checkpoint_every=args.checkpoint_every,
          resume_from=resume_from)


def cmd_eval(args):
    assert IMPORTS_OK, f"не импортировалось: {IMPORT_ERROR}; см. README"
    net = ChessNet()
    if args.checkpoint:
        agent = DQNAgent(seed=0)
        games_trained = agent.load(args.checkpoint)
        net = agent.net
        label = f"чекпоинт {args.checkpoint} ({games_trained} партий обучения)"
    else:
        zero_weights(net)                                                       # без --checkpoint оцениваем НУЛЕВУЮ сеть (блок 3.2 плана)
        label = "нулевая (необученная) сеть"
    result = evaluate(net, games=args.games, seed=args.eval_seed)
    print(f"сеть: {label}")
    print(f"партий: {result['games']}, seed {result['seed']}, "
          f"eps=0 (жадно), цвета чередуются, соперник -- случайный")
    print(f"побед {result['wins']}, ничьих {result['draws']}, "
          f"поражений {result['losses']}")
    print(f"win rate: {result['win_rate']:.1%} "
          f"(с ничьими за пол-очки: {result['score_rate']:.1%})")


def cmd_vs(args):
    assert IMPORTS_OK, f"не импортировалось: {IMPORT_ERROR}; см. README"
    if not os.path.exists(args.checkpoint):
        print(f"чекпоинт не найден: {args.checkpoint}")
        print("сначала: python chess_rl.py --train --episodes 1000")
        raise SystemExit(1)
    agent = DQNAgent(seed=0)
    games_trained = agent.load(args.checkpoint)
    print(f"дуэль против {args.checkpoint} ({games_trained} партий обучения)")
    human_white = args.color != "black"
    evaluate_vs_human(agent.net, human_color=chess.WHITE if human_white else chess.BLACK)


def cmd_export(args):
    assert IMPORTS_OK, f"не импортировалось: {IMPORT_ERROR}; см. README"
    if not os.path.exists(args.checkpoint):
        print(f"чекпоинт не найден: {args.checkpoint}")
        raise SystemExit(1)
    agent = DQNAgent(seed=0)
    agent.load(args.checkpoint)
    n = export(agent.net, args.out)
    print(f"weights.bin записан: {args.out}, {n} значений float32 LE")
    print("формат файла -- в шапке export_weights.py и в README")


def main():
    parser = argparse.ArgumentParser(
        description="учебный DQN на шахматах (семинар 8)")
    parser.add_argument("--train", action="store_true", help="обучение self-play")
    parser.add_argument("--eval", action="store_true",
                        help="оценка против случайного (без --checkpoint -- нулевая сеть)")
    parser.add_argument("--vs", action="store_true", help="дуэль с человеком")
    parser.add_argument("--export", action="store_true",
                        help="экспорт весов в weights.bin")
    parser.add_argument("--selftest", action="store_true", help="самопроверка")
    parser.add_argument("--episodes", type=int, default=1000,
                        help="партий обучения (по умолчанию 1000)")
    parser.add_argument("--seed", type=int, default=TRAIN_SEED,
                        help=f"seed обучения (по умолчанию {TRAIN_SEED})")
    parser.add_argument("--eval-seed", type=int, default=EVAL_SEED,
                        help=f"seed оценки (по умолчанию {EVAL_SEED})")
    parser.add_argument("--games", type=int, default=100,
                        help="партий для --eval (по умолчанию 100)")
    parser.add_argument("--checkpoint", default=None,
                        help="путь к checkpoint_NNNNN.pt")
    parser.add_argument("--dir", default=DEFAULT_RUN_DIR,
                        help="папка чекпоинтов и лога обучения")
    parser.add_argument("--csv", default=None,
                        help="файл лога обучения (по умолчанию <dir>/train_log.csv)")
    parser.add_argument("--checkpoint-every", type=int, default=1000,
                        help="чекпоинт каждые N партий")
    parser.add_argument("--resume", default=None,
                        help="путь к чекпоинту: продолжить обучение с него "
                             "(например runs/checkpoint_last.pt)")
    parser.add_argument("--color", choices=("white", "black"), default="white",
                        help="ваш цвет в --vs (по умолчанию белые)")
    parser.add_argument("--out", default="weights.bin",
                        help="куда писать weights.bin")
    args = parser.parse_args()

    if args.selftest:
        cmd_selftest()
    elif args.train:
        cmd_train(args)
    elif args.eval:
        cmd_eval(args)
    elif args.vs:
        cmd_vs(args)
    elif args.export:
        cmd_export(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
