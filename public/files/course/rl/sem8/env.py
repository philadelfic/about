# Среда шахмат: обёртка над python-chess (файл 4 из 9, на паре читается ПЕРВЫМ).
#
# Порядок чтения на паре: env -> network -> replay -> agent ->
# train/eval/CLI/export. Здесь: наблюдение 8x8x14, маска легальных ходов,
# вознаграждения и правила раннего выхода.
#
# Каноническая спецификация (S08-plan-v2.md, v2.1; раздел «Каноническая
# спецификация среды»):
#   * вход -- тензор 8x8x14: 12 каналов фигур (тип x цвет), 13-й «чей ход»,
#     14-й «права рокировки». Взятие на проходе в тензоре НЕ отражено --
#     честная оговорка «как в сапёре: картинка определяет не всё»;
#   * выход -- 4672 Q-значения = 64 клетки-источника x 73 плоскости хода
#     (56 линейных + 8 коневых + 9 превращений), кодировка AlphaZero;
#     нелегальные ходы маскируются -inf;
#   * вознаграждение: +1 победа / -1 поражение / 0 ничья и -0.005 за каждый свой ход;
#   * ранний выход: материальный перевес > 5 фигур или 50 полуходов без взятия.
#
# Правило исхода при раннем выходе -- утверждено О. 22.11.2026 (план v2.1,
# открытый вопрос 3 закрыт), закреплено в коде:
#   * перевес > 5 фигур -> победа стороны с перевесом;
#   * 50 полуходов без взятия -> ничья.
# «Перевес» считается по ЧИСЛУ фигур (короли не считаются, пешки считаются
# как фигуры) -- эта трактовка утверждена вместе с правилом (протокол 19.11, §7).

import chess
import numpy as np

# --- кодировка хода: 4672 = 64 клетки-источника x 73 плоскости (AlphaZero) ---
N_SQUARES = 64
N_PLANES = 73
N_ACTIONS = N_SQUARES * N_PLANES                                                # 4672

# 56 линейных плоскостей (0..55): 8 направлений x 7 дистанций.
# Направления заданы (dr, dc) ПО ДОСКЕ (не по цвету фигуры): N, NE, E, SE, S, SW, W, NW.
DIRECTIONS = ((1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1))
# 8 коневых плоскостей (56..63)
KNIGHT_DELTAS = ((2, 1), (2, -1), (1, 2), (1, -2), (-1, 2), (-1, -2), (-2, 1), (-2, -1))
# 9 плоскостей превращений (64..72): 3 направления x 3 фигуры (конь, слон, ладья).
# Ферзь уже покрывается линейным ходом, поэтому в девятке не участвует.
PROMO_PIECES = (chess.KNIGHT, chess.BISHOP, chess.ROOK)
PROMO_DC = (0, 1, -1)                                                           # направление превращения по файлу: прямо, вправо, влево

KNIGHT_PLANE = {d: 56 + i for i, d in enumerate(KNIGHT_DELTAS)}

# --- каналы наблюдения 8x8x14 ---
# 0..5 -- белые (пешка, конь, слон, ладья, ферзь, король); 6..11 -- чёрные;
# 12 -- чей ход (1.0 белые, 0.0 чёрные); 13 -- права рокировки (см. observation).
PIECE_CHANNELS = {}
for _i, _pt in enumerate((chess.PAWN, chess.KNIGHT, chess.BISHOP,
                          chess.ROOK, chess.QUEEN, chess.KING)):
    PIECE_CHANNELS[(_pt, chess.WHITE)] = _i
    PIECE_CHANNELS[(_pt, chess.BLACK)] = 6 + _i


# Ход -> индекс 0..4671: клетка-источник x 73 + номер плоскости.
# Превращение в ферзя кодируется линейной плоскостью (шаг вперёд/по диагонали),
# превращения в коня/слона/ладью -- плоскостями 64..72. Взятие на проходе --
# обычная диагональ линейной плоскости: кодировкой покрывается, хотя в тензоре
# право на него не отражено.
def move_to_index(board, move):
    frm = move.from_square
    r0, c0 = divmod(frm, 8)
    r1, c1 = divmod(move.to_square, 8)
    dr, dc = r1 - r0, c1 - c0
    if move.promotion is not None and move.promotion != chess.QUEEN:
        # 9 превращений: направление (прямо / вправо / влево по файлу) x фигура
        dir_i = 0 if dc == 0 else (1 if dc > 0 else 2)
        piece_i = PROMO_PIECES.index(move.promotion)
        plane = 64 + 3 * dir_i + piece_i
    elif (dr, dc) in KNIGHT_PLANE:
        plane = KNIGHT_PLANE[(dr, dc)]
    else:
        # линейный ход: направление по знакам приращений, дистанция 1..7
        dr_s = (dr > 0) - (dr < 0)
        dc_s = (dc > 0) - (dc < 0)
        dir_i = DIRECTIONS.index((dr_s, dc_s))
        dist = max(abs(dr), abs(dc))
        plane = 7 * dir_i + (dist - 1)
    return frm * N_PLANES + plane


# Обратное декодирование: индекс -> ход или None, если ход нелегален.
# Нужна позиция (board): у превращений направление «вперёд» зависит от цвета
# ходящего, а нелегальность проверяется по списку легальных ходов.
def index_to_move(board, index):
    frm, plane = divmod(index, N_PLANES)
    r0, c0 = divmod(frm, 8)
    piece = board.piece_type_at(frm)
    if plane < 56:                                                              # линейный: 7 дистанций на каждое из 8 направлений
        dir_i, dist0 = divmod(plane, 7)
        dr, dc = DIRECTIONS[dir_i]
        r1, c1 = r0 + dr * (dist0 + 1), c0 + dc * (dist0 + 1)
        # превращение в ферзя кодируется линейной плоскостью: это шаг пешки
        # на последнюю горизонталь; для остальных фигур флага нет
        promotion = chess.QUEEN if (piece == chess.PAWN and r1 in (0, 7)) else None
    elif plane < 64:                                                            # коневые
        dr, dc = KNIGHT_DELTAS[plane - 56]
        r1, c1 = r0 + dr, c0 + dc
        promotion = None
    else:                                                                       # превращения 64..72
        dir_i, piece_i = divmod(plane - 64, 3)
        dr = 1 if board.turn == chess.WHITE else -1
        dc = PROMO_DC[dir_i]
        r1, c1 = r0 + dr, c0 + dc
        promotion = PROMO_PIECES[piece_i]
    if not (0 <= r1 < 8 and 0 <= c1 < 8):
        return None
    # python-chess: square(файл, ранг); у нас r = ранг, c = файл
    move = chess.Move(frm, chess.square(c1, r1), promotion=promotion)
    return move if move in board.legal_moves else None


# Маска легальных ходов: 1.0 легален / 0.0 нет. Нелегальные глушатся -inf.
def legal_mask(board):
    mask = np.zeros(N_ACTIONS, dtype=np.float32)
    for mv in board.legal_moves:
        mask[move_to_index(board, mv)] = 1.0
    return mask


# Индексы легальных ходов одним массивом (для буфера и случайных ходов).
def legal_indices(board):
    return np.array([move_to_index(board, mv) for mv in board.legal_moves],
                    dtype=np.int64)


# Доска -> тензор (14, 8, 8) float32. Все значения кратны 1/8.
# 14-й канал: права рокировки упакованы в одно число без коллизий --
# двоичные разряды 1.0 / 0.5 / 0.25 / 0.125 для (белые K, белые Q,
# чёрные k, чёрные q); сумма любого набора уникальна.
def observation(board):
    obs = np.zeros((14, 8, 8), dtype=np.float32)
    for sq, piece in board.piece_map().items():
        r, c = divmod(sq, 8)
        obs[PIECE_CHANNELS[(piece.piece_type, piece.color)], r, c] = 1.0
    obs[12] = 1.0 if board.turn == chess.WHITE else 0.0
    rights = 0.0
    if board.has_kingside_castling_rights(chess.WHITE):
        rights += 1.0
    if board.has_queenside_castling_rights(chess.WHITE):
        rights += 0.5
    if board.has_kingside_castling_rights(chess.BLACK):
        rights += 0.25
    if board.has_queenside_castling_rights(chess.BLACK):
        rights += 0.125
    obs[13] = rights
    return obs


# Число фигур (белые, чёрные). Короли не считаются, пешки считаются.
def material_count(board):
    white = black = 0
    for piece in board.piece_map().values():
        if piece.piece_type == chess.KING:
            continue
        if piece.color == chess.WHITE:
            white += 1
        else:
            black += 1
    return white, black


# Эпизод = партия; агент играет сам с собой (self-play), сторонами по очереди.
# step() возвращает вознаграждение ХОДЯЩЕМУ: -0.005 за каждый свой ход плюс
# исход +1/-1/0, если партия этой партией закончилась. Вознаграждение в сапёре
# было той же формы -- изменилась только среда.
class ChessEnv:
    STEP_COST = -0.005                                                          # за каждый свой ход (Каноническая спецификация)
    MATERIAL_LIMIT = 5                                                          # перевес больше 5 фигур -> ранний выход
    QUIET_PLIES = 50                                                            # 50 полуходов без взятия -> ничья (ранний выход)
    MAX_PLIES = 2000                                                            # страховка от зависшей партии; нормой не достигается

    def __init__(self):
        self.board = chess.Board()
        self.quiet_plies = 0                                                    # полуходов с момента последнего взятия

    # Новая партия; возвращает наблюдение начальной позиции.
    def reset(self):
        self.board = chess.Board()
        self.quiet_plies = 0
        return observation(self.board)

    # Применить ход; вернуть (наблюдение, вознаграждение, done, info) для ходившего.
    def step(self, move):
        is_capture = self.board.is_capture(move)
        mover = self.board.turn                                                 # кто ходит СЕЙЧАС, до применения хода
        self.board.push(move)
        if is_capture:
            self.quiet_plies = 0
        else:
            self.quiet_plies += 1

        reward = self.STEP_COST
        done = False
        winner = None                                                           # None = ничья или партия не кончена
        reason = None
        if self.board.is_checkmate():
            done, winner, reason = True, mover, "mate"
        elif self.board.is_game_over():
            # прочие автоматические ничьи шахмат: пат, голые короли, 75 ходов,
            # пятикратное повторение -- до них обычно не доходит: раньше
            # срабатывают правила раннего выхода
            done, reason = True, "chess_rules_draw"
        else:
            white, black = material_count(self.board)
            diff = white - black
            if abs(diff) > self.MATERIAL_LIMIT:
                # Утверждено О. 22.11.2026: победа стороны с перевесом
                done = True
                winner = chess.WHITE if diff > 0 else chess.BLACK
                reason = "material_advantage"
            elif self.quiet_plies >= self.QUIET_PLIES:
                # Утверждено О. 22.11.2026: 50 полуходов без взятия = ничья
                done, reason = True, "quiet_50"
        if done:
            if winner is None:
                pass                                                            # ничья: исход 0
            elif winner == mover:
                reward += 1.0
            else:
                reward -= 1.0
        if self.board.ply() >= self.MAX_PLIES:                                  # страховка, сюда не доходим
            raise RuntimeError("партия превысила MAX_PLIES -- правила раннего "
                               "выхода обязаны были её закончить раньше")
        info = {"winner": winner, "reason": reason,
                "quiet_plies": self.quiet_plies}
        return observation(self.board), reward, done, info
