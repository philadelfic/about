# Цикл обучения self-play (файл 6 из 9, блок 3.1 плана, читается бегло).
#
# Схема: агент играет сам с собой, каждый ход обеих сторон падает в буфер
# (с точки зрения ходившего), после каждого хода -- один шаг обучения на
# случайном батче буфера; каждые 500 шагов среды -- копия весов в целевую сеть.
# Лог (steps, loss, epsilon, длины партий) -- в консоль и CSV: по CSV строится
# кривая loss первых 1000 партий (метка плана «нужно посчитать»).
# Чекпоинты: checkpoint_NNNNN.pt каждые 1000 партий + checkpoint_last.pt.

import csv
import json
import os
import platform
import sys
import time
from collections import deque

import chess

from agent import DQNAgent
from env import ChessEnv, legal_indices

CSV_COLUMNS = ("episode", "elapsed_s", "env_steps", "epsilon", "loss_avg",
               "plies_avg", "white_wins", "black_wins", "draws")


# Фиксация условий прогона: команда, версии, машина (детерминизм протокола).
# При продолжении (--resume) сессии дописываются в список sessions.
def write_run_meta(path, episodes, seed, out_dir, csv_path, resume_from=None):
    meta = {
        "command": "python " + " ".join(sys.argv[1:]),
        "start": time.strftime("%Y-%m-%d %H:%M:%S"),
        "episodes": episodes,
        "seed": seed,
        "out_dir": str(out_dir),
        "csv_path": str(csv_path),
        "python": platform.python_version(),
        "torch": __import__("torch").__version__,
        "chess": chess.__version__,
        "platform": platform.platform(),
        "machine": platform.machine(),
        "cpu": os.environ.get("PROCESSOR_IDENTIFIER", platform.processor()),
        "torch_threads": __import__("torch").get_num_threads(),
    }
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            old = json.load(fh)
        meta["start"] = old.get("start", meta["start"])
        meta["sessions"] = old.get("sessions", [])
        if old.get("command") and not meta["sessions"]:
            meta["sessions"] = [{"start": old.get("start"), "resume_from": None}]
    else:
        meta["sessions"] = []
    meta["sessions"].append({"start": meta["start"], "resume_from": resume_from})
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(meta, fh, ensure_ascii=False, indent=2)
    return meta


# Последняя строка лога: (elapsed, белые, чёрные, ничьи) -- для продолжения.
def _read_last_csv_row(csv_path):
    with open(csv_path, encoding="utf-8") as fh:
        rows = list(csv.reader(fh))
    last = rows[-1]
    return float(last[1]), int(last[6]), int(last[7]), int(last[8])


# Self-play обучение; печатает лог, пишет CSV и чекпоинты. Возвращает агента.
# resume_from -- путь к чекпоинту: продолжаем с числа партий из него
# (веса, целевая сеть, оптимизатор и счётчик шагов восстанавливаются;
# буфер опыта и RNG-потоки начинаются заново -- это честно фиксируется
# в протоколе). CSV и лог дописываются к существующим.
def train(episodes=1000, seed=42, out_dir="runs", csv_path=None,
          log_every=10, checkpoint_every=1000, resume_from=None):
    os.makedirs(out_dir, exist_ok=True)
    os.makedirs(os.path.dirname(os.path.abspath(csv_path)), exist_ok=True)
    write_run_meta(os.path.join(out_dir, "run_meta.json"),
                   episodes, seed, out_dir, csv_path, resume_from)
    print(f"seed {seed} · {platform.platform()} · {platform.machine()}", flush=True)

    agent = DQNAgent(seed=seed)
    start_game = 1
    if resume_from:
        done_games = agent.load(resume_from)
        start_game = done_games + 1
        print(f"продолжение: загружен {resume_from} ({done_games} партий), "
              f"идём до {episodes}", flush=True)
    env = ChessEnv()
    losses = deque(maxlen=200)                                                  # последние значения loss (окно усреднения)
    plies_hist = deque(maxlen=100)                                              # длины последних партий
    white_wins = black_wins = draws = 0
    continue_csv = resume_from is not None and os.path.exists(csv_path)
    elapsed_base = 0.0
    if continue_csv:
        # лог может быть длиннее чекпоинта (процесс оборвался между
        # чекпоинтами): обрезаем строки старше точки продолжения,
        # чтобы в CSV не осталось дубликатов номеров партий
        rows = list(csv.reader(open(csv_path, encoding="utf-8")))
        header, body = rows[0], rows[1:]
        keep = [r for r in body if int(r[0]) < start_game]
        if len(keep) != len(body):
            with open(csv_path, "w", newline="", encoding="utf-8") as rf:
                writer = csv.writer(rf)
                writer.writerow(header)
                writer.writerows(keep)
            print(f"лог обрезан до чекпоинта: строк {len(body)} -> {len(keep)}",
                  flush=True)
        elapsed_base, white_wins, black_wins, draws = _read_last_csv_row(csv_path)
    t0 = time.time() - elapsed_base                                             # elapsed в CSV -- чистое время обучения
    fh = open(csv_path, "a" if continue_csv else "w", newline="", encoding="utf-8")
    writer = csv.writer(fh)
    if not continue_csv:
        writer.writerow(CSV_COLUMNS)

    for game_no in range(start_game, episodes + 1):
        eps = agent.epsilon(game_no - 1)
        obs = env.reset()
        plies = 0
        while True:
            move, idx = agent.choose(env.board, eps)
            next_obs, reward, done, info = env.step(move)
            # следующий легальный набор нужен для маски в TD-цели;
            # у финального шага цели нет -- кладём None
            next_legal = legal_indices(env.board) if not done else None
            agent.buffer.add(obs, idx, reward, next_obs, next_legal, done)
            obs = next_obs
            plies += 1
            agent.env_steps += 1
            if agent.env_steps % DQNAgent.TARGET_SYNC_STEPS == 0:
                agent.sync_target()
            loss = agent.learn()                                                # один шаг обучения после каждого хода
            if loss is not None:
                losses.append(loss)
            if done:
                if info["winner"] is None:
                    draws += 1
                elif info["winner"] == chess.WHITE:
                    white_wins += 1
                else:
                    black_wins += 1
                break
        plies_hist.append(plies)

        if game_no % log_every == 0 or game_no == episodes:
            elapsed = time.time() - t0
            row = (game_no, round(elapsed, 1), agent.env_steps,
                   round(eps, 4),
                   round(sum(losses) / len(losses), 6) if losses else "",
                   round(sum(plies_hist) / len(plies_hist), 1),
                   white_wins, black_wins, draws)
            writer.writerow(row)
            fh.flush()                                                          # живой хвост для «чисел с экрана» (блок 3.1–3.3 плана)
            print(f"партия {game_no:>6}  шагов {agent.env_steps:>7}  "
                  f"eps {eps:.4f}  loss {row[4]}  "
                  f"длина {row[5]:>5}  б{white_wins}/ч{black_wins}/н{draws}  "
                  f"{elapsed:.0f} с", flush=True)
        if game_no % checkpoint_every == 0 or game_no == episodes:
            agent.save(os.path.join(out_dir, f"checkpoint_{game_no:05d}.pt"), game_no)
            agent.save(os.path.join(out_dir, "checkpoint_last.pt"), game_no)

    fh.close()
    print(f"готово: {episodes} партий за {time.time() - t0:.0f} с; "
          f"чекпоинты в {out_dir}", flush=True)
    return agent
