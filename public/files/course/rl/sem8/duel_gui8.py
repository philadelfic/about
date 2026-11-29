# duel_gui8 -- мост «наш бэк + GUI студента» для дуэли семинара 8.
#
# Каноническая спецификация (S08-plan-v2.md): GUI студента -- морда (pygame, анимации,
# БЕЗ правил), наш бэк -- правила и сеть. Файлы студента в "student`s help/" не
# модифицируются: мост наследует их ChessEnvironment подклассом и синхронизирует
# ПОЛНУЮ позицию после каждого полухода -- рокировка, взятие на проходе и
# превращение корректны по построению. Нелегальный ход мыши не применяется:
# валидация идёт по python-chess ДО применения к доске.
#
# Режимы:
#   --duel [--checkpoint PATH] [--color white|black] [--no-animation] [--ply-frames N]
#         человек мышью против сети (без --checkpoint -- дуэльный чекпоинт
#         раскладки, если он есть; иначе против случайного)
#   --display [--checkpoint PATH] [--moves e2e4,e7e5,...] [--no-animation] [--ply-frames N]
#         показ партии: сеть против случайного (хук открытия) или готовый список ходов
#   --selftest
#         headless-сверка моста с python-chess (без pygame и torch)
#
# Две раскладки (детект автоматический; можно форсировать --chess-rl-dir и --student-dir):
#   репозиторий: мост лежит в tools/, рядом chess_rl (student-code/in-class) и морда
#   (student`s help/chess-rl-environment);
#   pack (раздаётся студентам): мост лежит в папке рядом с chess_rl/, chess-gui/ и
#   checkpoints/checkpoint_10000.pt. В pack дуэль без --checkpoint идёт против 10k,
#   против СВОЕЙ сети: --duel --checkpoint chess_rl/runs/checkpoint_00100.pt.
#   Превращение мышью -- автоматом в ферзя. На колабе окна нет -- там ASCII-дуэль
#   chess_rl.py --vs.
#
# Запуск из любой папки (пути берутся от __file__):
#   репозиторий: python tools/duel_gui8.py --duel --checkpoint student-code/solutions/chess-10000/checkpoint_10000.pt
#   pack:        python duel_gui8.py --duel [--checkpoint chess_rl/runs/checkpoint_00100.pt]
#
# На проекторной машине: pip install pygame==2.6.1 (torch/chess/numpy -- уже стоят для
# chess_rl); прогнать --selftest в том же терминале, где будет дуэль.

import argparse
import random
import sys
from collections import deque
from pathlib import Path

import chess

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, OSError):
    pass

HERE = Path(__file__).resolve().parent
UNIT_ROOT = HERE.parent

# Раскладка «репозиторий» (лекторская) и раскладка «pack» (раздаётся студентам после пары).
REPO_STUDENT_DIR = UNIT_ROOT / "student`s help" / "chess-rl-environment"
REPO_CHESS_RL_DIR = UNIT_ROOT / "student-code" / "in-class" / "chess_rl"
REPO_CHECKPOINT = UNIT_ROOT / "student-code" / "solutions" / "chess-10000" / "checkpoint_10000.pt"
PACK_CHESS_RL_DIR = HERE / "chess_rl"                                           # мост лежит рядом с chess_rl/ ...
PACK_STUDENT_DIR = HERE / "chess-gui"                                           # ...и с папкой морды (в pack имя без кавычки)
PACK_CHECKPOINT = HERE / "checkpoints" / "checkpoint_10000.pt"

EVAL_SEED = 1042                                                                # тот же seed-правило оценки, что у chess_rl (консистентность, не метрика)


# (chess_rl_dir, student_dir, чекпоинт-10k, имя раскладки) или (None, None, None, ...).
def detect_layout(chess_rl_dir=None, student_dir=None):
    if chess_rl_dir is not None and student_dir is not None:                    # ручной форс флагами CLI
        return chess_rl_dir, student_dir, None, "по флагам CLI"
    if (REPO_CHESS_RL_DIR / "env.py").exists() and REPO_STUDENT_DIR.exists():
        return REPO_CHESS_RL_DIR, REPO_STUDENT_DIR, REPO_CHECKPOINT, "репозиторий"
    if (PACK_CHESS_RL_DIR / "env.py").exists() and PACK_STUDENT_DIR.exists():
        return PACK_CHESS_RL_DIR, PACK_STUDENT_DIR, PACK_CHECKPOINT, "pack"
    return None, None, None, None


LAYOUT = detect_layout()
if LAYOUT[0] is not None:
    for _p in (str(LAYOUT[0]), str(LAYOUT[1])):
        if _p not in sys.path:
            sys.path.insert(0, _p)


# python-chess фигура -> код студента 'wP'/'bK' или None.
def _code_of(piece):
    if piece is None:
        return None
    return ("w" if piece.color == chess.WHITE else "b") + piece.symbol().upper()


# python-chess доска -> матрица 8x8 кодов студента; row 0 = ранг 8.
def position_cells(board):
    cells = [[None] * 8 for _ in range(8)]
    for sq, piece in board.piece_map().items():
        cells[7 - chess.square_rank(sq)][chess.square_file(sq)] = _code_of(piece)
    return cells


# Подклассы поверх кода студента; их файлы не меняются.
def build_gui_classes():
    from src import AppConfig, ChessEnvironment
    from src.board import BoardChange, LETTERS, Move, Piece

    kind_by_letter = {v: k for k, v in LETTERS.items()}

    def parse_cell(value):
        if value is None:
            return None
        if (not isinstance(value, str) or len(value) != 2
                or value[0] not in "wb" or value[1] not in kind_by_letter):
            raise ValueError(f"не код фигуры: {value!r}")
        return Piece("white" if value[0] == "w" else "black", kind_by_letter[value[1]])

    # (from_sq, to_sq, code, captured_code) в координатах python-chess -> их Move.
    def student_move(info):
        frm, to, code, captured_code = info
        piece = parse_cell(code)
        captured = parse_cell(captured_code)
        return Move((7 - chess.square_rank(frm), chess.square_file(frm)),
                    (7 - chess.square_rank(to), chess.square_file(to)),
                    piece, captured)

    # GUI студента + наш валидатор. reset/undo в дуэли отключены.
    class BridgedEnv(ChessEnvironment):
        def __init__(self, render_mode=None, config=None):
            super().__init__(render_mode=render_mode, config=config)
            self._validator = None                                              # callable(action) -> chess.Move | None
            self._applied = deque()                                             # легальные мышиные ходы, ожидающие бэка
            self._warned = False

        # Полная синхронизация позиции (рокировка/ep/превращение корректны).
        def set_position(self, cells, last_move=None):
            board = self.board
            if len(cells) != 8 or any(len(row) != 8 for row in cells):
                raise ValueError("матрица позиции должна быть 8x8")
            board._cells = [[parse_cell(v) for v in row] for row in cells]
            board._history.clear()
            if last_move is not None:
                board._history.append(student_move(last_move))                  # подсветка последнего хода
            board.revision += 1
            self._notify(BoardChange("reset"))
            return self.get_state()

        def step(self, action):
            if self._validator is None:                                         # display-режим: как у студента
                return super().step(action)
            move = self._validator(action)
            if move is None:
                return self.get_state(), {
                    "applied": False, "reason": "illegal",
                    "source": action[0], "target": action[1],
                }
            out = super().step(action)
            self._applied.append(move)
            return out

        def undo(self):
            if self._validator is not None:
                if not self._warned:
                    print("в дуэли отмена и сброс отключены")
                    self._warned = True
                return False
            return super().undo()

        def reset(self):
            if self._validator is not None:
                self.undo()
                return self.get_state()
            return super().reset()

        def drain_applied(self):
            moves = list(self._applied)
            self._applied.clear()
            return moves

    return AppConfig, BridgedEnv


# Правила и ход партии: наш ChessEnv (chess_rl), вознаграждения и ранний выход.
class Backend:
    def __init__(self):
        from env import ChessEnv                                                # chess_rl: numpy нужен, torch -- нет

        self.game = ChessEnv()
        self._done = False
        self._result = None

    # Клик мыши (row, col) -> легальный chess.Move или None. Пешка на 8-ю -- ферзь.
    def legal_move(self, action):
        (r0, c0), (r1, c1) = action
        frm = chess.square(c0, 7 - r0)
        to = chess.square(c1, 7 - r1)
        board = self.game.board
        move = chess.Move(frm, to)
        if move not in board.legal_moves:
            piece = board.piece_type_at(frm)
            if piece == chess.PAWN and 7 - r1 in (0, 7):
                move = chess.Move(frm, to, promotion=chess.QUEEN)
            if move not in board.legal_moves:
                return None
        return move

    # Применить ход к бэку; вернуть (done, info, last_move_info).
    def push(self, move):
        board = self.game.board
        piece_code = _code_of(board.piece_at(move.from_square))
        captured_code = (_code_of(board.piece_at(move.to_square))
                         if board.is_capture(move) else None)
        _, _, done, info = self.game.step(move)
        if done and not self._done:
            self._done = True
            winner = info["winner"]
            if winner is None:
                self._result = f"ничья ({info['reason']})"
            else:
                self._result = ("победа белых" if winner == chess.WHITE else "победа чёрных") \
                    + f" ({info['reason']})"
        last = (move.from_square, move.to_square, piece_code, captured_code)
        return done, info, last


# Чекпоинт -> (net, greedy_fn). torch нужен только здесь.
def load_network(checkpoint_path):
    checkpoint_path = Path(checkpoint_path)
    from agent import DQNAgent, greedy_index

    agent = DQNAgent(seed=0)
    games = agent.load(str(checkpoint_path))
    print(f"сеть загружена: {checkpoint_path.name} ({games} партий обучения)")
    return agent.net, greedy_index


def announce(result):
    if result:
        print(f"партия окончена: {result}")


# Главный цикл: один кадр = обработка мышиных ходов + максимум один ход сети.
def run_gui(gui, backend, net_move, human_color, ply_frames, scripted=None, banner=None):
    game = backend.game
    last_info = None
    gui.set_position(position_cells(game.board))
    frame = 0
    if banner:
        print(banner)
    while True:
        for move in gui.drain_applied():
            done, info, last = backend.push(move)
            print(f"ваш ход: {move.uci()}")
            gui.set_position(position_cells(game.board), last)
            announce(backend._result)
            last_info = info
            break                                                               # один мышиный ход за кадр -- анимация успевает
        if scripted is None and not backend._done \
                and game.board.turn != human_color and frame % ply_frames == 0:
            move = net_move(game.board)
            if move is None:
                pass                                                            # нет легальных ходов -- партия уже закончилась
            else:
                done, info, last = backend.push(move)
                print(f"ход сети: {move.uci()}")
                gui.set_position(position_cells(game.board), last)
                announce(backend._result)
        if scripted is not None:
            if frame % ply_frames == 0:
                try:
                    raw = next(scripted)
                except StopIteration:
                    print("партия показана полностью")
                    scripted = None
                else:
                    if raw in game.board.legal_moves:
                        done, info, last = backend.push(raw)
                        print(f"ход {frame // ply_frames + 1}: {raw.uci()}")
                        gui.set_position(position_cells(game.board), last)
                        announce(backend._result)
                    else:
                        print(f"ход не легален, пропущен: {raw}")
        frame += 1
        if not gui.render():
            break


def cmd_duel(args):
    from src import AppConfig
    _, BridgedEnv = build_gui_classes()
    config = AppConfig(animation_enabled=not args.no_animation,
                       animation_duration_ms=0 if args.no_animation else 200)
    backend = Backend()
    net_move = None
    if args.checkpoint:
        net, greedy_index = load_network(args.checkpoint)
        from env import index_to_move

        def net_move(board):
            with __import__("torch").no_grad():
                idx = greedy_index(net, board)
            return index_to_move(board, int(idx))
    else:
        rng = random.Random(EVAL_SEED)
        from env import index_to_move, legal_indices

        def net_move(board):
            return index_to_move(board, int(rng.choice(legal_indices(board))))
        print("чекпоинт не задан: сеть заменяет случайный ход (демо-режим)")
    human_color = chess.WHITE if args.color == "white" else chess.BLACK
    side = "белыми" if human_color == chess.WHITE else "чёрными"
    banner = (f"вы играете {side}; ход мышью (перетащите или клик-клик); "
              f"нелегальный ход не применяется; выход -- закрыть окно")
    with BridgedEnv("human", config) as gui:
        gui._validator = backend.legal_move
        run_gui(gui, backend, net_move, human_color, args.ply_frames, banner=banner)


# Файл партии-хука: строки '#' -- комментарии, дальше UCI через запятую/перевод строки.
def load_moves_file(path):
    text = Path(path).read_text(encoding="utf-8")
    body = "\n".join(line for line in text.splitlines() if not line.strip().startswith("#"))
    raw = [chunk.strip() for chunk in body.replace("\n", ", ").split(",") if chunk.strip()]
    if not raw:
        raise SystemExit(f"в файле нет ходов: {path}")
    print(f"партия-хук: {Path(path).name}, полуходов {len(raw)}")
    return [chess.Move.from_uci(piece) for piece in raw]


def cmd_display(args):
    from src import AppConfig
    _, BridgedEnv = build_gui_classes()
    config = AppConfig(animation_enabled=not args.no_animation,
                       animation_duration_ms=0 if args.no_animation else 200)
    backend = Backend()
    if args.moves_file:
        moves = load_moves_file(args.moves_file)
        scripted = iter(moves)
        net_move = None
    elif args.moves:
        moves = [chess.Move.from_uci(raw.strip()) for raw in args.moves.split(",") if raw.strip()]
        scripted = iter(moves)
        net_move = None
    else:
        if args.checkpoint:
            net, greedy_index = load_network(args.checkpoint)
            from env import index_to_move, legal_indices

            rng = random.Random(EVAL_SEED)

            def net_move(board):
                if board.turn == chess.WHITE:
                    with __import__("torch").no_grad():
                        idx = greedy_index(net, board)
                    return index_to_move(board, int(idx))
                return index_to_move(board, int(rng.choice(legal_indices(board))))
            print("хук открытия: обученная сеть белыми против случайного")
        else:
            rng = random.Random(EVAL_SEED)
            from env import index_to_move, legal_indices

            def net_move(board):
                return index_to_move(board, int(rng.choice(legal_indices(board))))
            print("без чекпоинта: случайная против случайной (сеть придёт с --checkpoint)")
        scripted = None
    banner = ("показ партии; машина делает ход сама; выход -- закрыть окно; "
              "против СВОЕЙ сети: --display --checkpoint chess_rl/runs/checkpoint_00100.pt")
    with BridgedEnv("human", config) as gui:
        run_gui(gui, backend, net_move, chess.WHITE, args.ply_frames, scripted,
                banner=banner)


# Headless-сверка моста с python-chess: без pygame и torch.
def cmd_selftest(layout_name):
    print(f"раскладка: {layout_name}")
    from src import ChessEnvironment                                            # pygame не импортируется: render_mode=None
    _, BridgedEnv = build_gui_classes()

    backend = Backend()
    game = backend.game

    # [1] стартовая позиция: 32 фигуры, маппинг координат сходится
    gui = BridgedEnv(None)
    gui.set_position(position_cells(game.board))
    state = gui.get_state()
    assert state[6][4] == "wP" and state[1][4] == "bP" and state[0][4] == "bK" \
        and state[7][4] == "wK", "маппинг стартовой позиции сломан"
    assert sum(v is not None for row in state for v in row) == 32
    print("[1] стартовая позиция: 32 фигуры, e2=wP, e7=bP, e8=bK -- ok")

    # [2] ход e2e4: бэк и GUI совпадают, подсветка последнего хода записана
    mv = chess.Move.from_uci("e2e4")
    assert mv in game.board.legal_moves
    _, _, last = backend.push(mv)
    gui.set_position(position_cells(game.board), last)
    state = gui.get_state()
    assert state[6][4] is None and state[4][4] == "wP", "e2e4 не синхронизирован"
    assert gui.board.last_move is not None, "подсветка последнего хода потеряна"
    print("[2] e2e4: GUI совпал с бэком, last_move подсвечен -- ok")

    # [3] валидатор мыши: легальный клик применяется, нелегальный -- нет
    gui._validator = backend.legal_move
    out_state, info = gui.step(((6, 4), (4, 4)))                                # e2-e4 уже сделан и ход чёрных
    assert info["applied"] is False and info["reason"] == "illegal", \
        "клик белыми при ходе чёрных должен быть отклонён"
    _, _, last_b = backend.push(chess.Move.from_uci("e7e5"))
    gui.set_position(position_cells(game.board), last_b)
    out_state, info = gui.step(((6, 3), (4, 3)))                                # d2-d4: ход белых
    assert info["applied"] is True, "легальный клик d2d4 не применился"
    (queued,) = gui.drain_applied()
    assert queued.uci() == "d2d4", f"в очереди {queued.uci()}, а не d2d4"
    done, _, last = backend.push(queued)
    gui.set_position(position_cells(game.board), last)
    assert gui.get_state() == position_cells(game.board), "GUI и бэк разошлись после d2d4"
    print("[3] мышь: легальный применяется, нелегальный нет, очередь сходится -- ok")

    # [4] рокировка: король и ладья оба на месте после полной синхронизации
    board = chess.Board("r3k2r/8/8/8/8/8/8/R3K2R w KQkq - 0 1")
    board.push(chess.Move.from_uci("e1g1"))
    gui.set_position(position_cells(board))
    state = gui.get_state()
    assert state[7][6] == "wK" and state[7][5] == "wR" and state[7][4] is None \
        and state[7][7] is None, "рокировка: король и ладья не на местах"
    print("[4] рокировка e1g1: король g1, ладья f1 -- ok")

    # [5] взятие на проходе: взятая пешка исчезла
    board = chess.Board(
        "rnbqkbnr/ppp1pppp/8/8/3pP3/8/PPPP1PPP/RNBQKBNR b KQkq e3 0 3")
    board.push(chess.Move.from_uci("d4e3"))
    gui.set_position(position_cells(board))
    state = gui.get_state()
    assert state[4][4] is None and state[5][4] == "bP", "взятие на проходе не отрисовано"
    print("[5] взятие на проходе d4e3: пешка e4 снята -- ok")

    # [6] превращение: пешка стала ферзём
    board = chess.Board("2k5/4P3/8/8/8/8/8/2K5 w - - 0 1")
    board.push(chess.Move.from_uci("e7e8q"))
    gui.set_position(position_cells(board))
    assert gui.get_state()[0][4] == "wQ", "превращение не отрисовано"
    print("[6] превращение e7e8q: на e8 ферзь -- ok")

    # [7] мусорный код и кривая матрица отклоняются
    for bad in ([["wX"] + [None] * 7] + [[None] * 8] * 7, [[None]]):
        try:
            gui.set_position(bad)
            raise SystemExit(f"set_position принял мусор: {bad[:1]}")
        except ValueError:
            pass
    print("[7] set_position отклоняет мусор -- ok")

    print("параметров сети мост не грузит; torch/pygame не нужны в selftest")
    print("ok")


def main():
    parser = argparse.ArgumentParser(
        description="мост «наш бэк (python-chess) + GUI студента» -- семинар 8")
    parser.add_argument("--duel", action="store_true",
                        help="человек мышью против сети/случайного")
    parser.add_argument("--display", action="store_true",
                        help="показ партии в окне (хук открытия или --moves)")
    parser.add_argument("--selftest", action="store_true", help="headless-сверка моста")
    parser.add_argument("--checkpoint", default=None,
                        help="путь к checkpoint_NNNNN.pt (по умолчанию: дуэльный 10k "
                             "текущей раскладки)")
    parser.add_argument("--color", choices=("white", "black"), default="white",
                        help="ваш цвет в --duel (по умолчанию белые)")
    parser.add_argument("--moves", default=None,
                        help="список ходов UCI через запятую для --display")
    parser.add_argument("--moves-file", default=None,
                        help="файл партии-хука (tools/reports/hook_game_10000.txt) для --display")
    parser.add_argument("--chess-rl-dir", default=None,
                        help="папка chess_rl (форс; задавать парой с --student-dir)")
    parser.add_argument("--student-dir", default=None,
                        help="папка морды студента (форс; задавать парой с --chess-rl-dir)")
    parser.add_argument("--no-animation", action="store_true",
                        help="без анимации (слабая машина)")
    parser.add_argument("--ply-frames", type=int, default=20,
                        help="кадров между ходами машины (по умолчанию 20)")
    args = parser.parse_args()
    if sum(bool(x) for x in (args.duel, args.display, args.selftest)) != 1:
        parser.print_help()
        raise SystemExit("\nнужен ровно один режим: --duel | --display | --selftest")
    if args.chess_rl_dir or args.student_dir:
        if not (args.chess_rl_dir and args.student_dir):
            raise SystemExit("флаги --chess-rl-dir и --student-dir задаются парой")
        for _p in (args.chess_rl_dir, args.student_dir):
            if _p not in sys.path:
                sys.path.insert(0, _p)
        chess_rl_dir, student_dir = Path(args.chess_rl_dir), Path(args.student_dir)
        if not (chess_rl_dir / "env.py").exists():
            raise SystemExit(f"в {chess_rl_dir} нет env.py")
        if not (student_dir / "src").exists():
            raise SystemExit(f"в {student_dir} нет пакета src/")
        _, _, default_checkpoint, layout_name = detect_layout(chess_rl_dir, student_dir)
    else:
        chess_rl_dir, student_dir, default_checkpoint, layout_name = LAYOUT
        if chess_rl_dir is None:
            raise SystemExit(
                "не нашёл chess_rl/ и папку морды. Искал:\n"
                f"  репо: {REPO_CHESS_RL_DIR}\n  репо: {REPO_STUDENT_DIR}\n"
                f"  pack: {PACK_CHESS_RL_DIR}\n  pack: {PACK_STUDENT_DIR}\n"
                "или задай оба флага --chess-rl-dir и --student-dir")
    if args.checkpoint is None and (args.duel or args.display):
        args.checkpoint = default_checkpoint if default_checkpoint is not None \
            and Path(default_checkpoint).exists() else None
    elif args.checkpoint is not None and not Path(args.checkpoint).exists():
        alt = UNIT_ROOT / args.checkpoint
        if alt.exists():
            args.checkpoint = alt
        else:
            raise SystemExit(f"чекпоинт не найден: {args.checkpoint}")
    if args.selftest:
        cmd_selftest(layout_name)
    elif args.duel:
        cmd_duel(args)
    else:
        cmd_display(args)


if __name__ == "__main__":
    main()
