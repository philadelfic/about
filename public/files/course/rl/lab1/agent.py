"""Агент: ε-жадный выбор с маской, буфер опыта, TD-цель, шаг обучения.

ЗАГОТОВКА С ПРОПУСКАМИ. Готов буфер: это техника хранения, а не предмет
работы. Пропущены четыре места, где живёт DQN:

    * masked_q        — что делать с занятыми клетками (маска);
    * choose_action   — ε-жадный выбор поверх маски;
    * td_targets      — цель TD: r для терминального перехода, иначе r + γ·max Q;
    * update          — собрать батч, посчитать цели, один шаг сети, иногда
                        скопировать веса в целевую сеть.

Знак второго члена — главная тонкость этой работы
--------------------------------------------------
Наблюдение всегда от лица ходящего. Значит, в следующей позиции за доску
садится противник, и Q_target(s', ·) — это его ценность, а не наша. Игра с
нулевой суммой: его выигрыш — наш проигрыш. Поэтому цель TD считается с
минусом:

    y = r − γ · (1 − done) · max Q_target(s', ·)

Проверено на эталонном прогоне: без минуса сеть видит только «победа +1,
всё остальное 0», перестаёт отличать ничью от поражения — блокировать
угрозу незачем, — и в оценке на 1 000 партиях получается 549 поражений.
С минусом те же 3 000 партий обучения дают 25 поражений и 88 % побед.
Штрафовать себя за проигранный ход (r = −1) тоже можно — тогда объявите
это в отчёте: числа от такого выбора меняются.

Три вещи, на которых спотыкаются все (семинар 8, «Формула TD и три опоры»):

    1. Маска нужна дважды: при выборе хода и в цели TD. Без маски в цели
       максимум по следующей позиции возьмёт невозможный ход.
    2. Терминальный переход: при done = 1 цель равна r, второе слагаемое
       не подставляется — позиции, в которую можно сходить, уже нет.
    3. -inf · 0 = nan: у терминального перехода маска на следующем
       наблюдении сплошная, и произвольное «-inf умноженное на ноль»
       отравит весь батч. Поэтому (1 - done) умножаем, а не маскируем
       после умножения, и отдельно чиним пустой максимум.
"""

from __future__ import annotations

import numpy as np

from network import QNet


class ReplayBuffer:
    """Кольцевой буфер переходов (s, a, r, s', done). Готов, менять не нужно."""

    def __init__(self, capacity: int = 50_000, seed: int = 0) -> None:
        self.capacity = capacity
        self.rng = np.random.default_rng(seed)
        self.data: list[tuple] = []
        self.pos = 0

    def push(self, obs, action, reward, next_obs, done) -> None:
        row = (tuple(obs), int(action), float(reward), tuple(next_obs), bool(done))
        if len(self.data) < self.capacity:
            self.data.append(row)
        else:
            self.data[self.pos] = row
            self.pos = (self.pos + 1) % self.capacity

    def sample(self, batch_size: int):
        idx = self.rng.integers(0, len(self.data), size=batch_size)
        rows = [self.data[i] for i in idx]
        X = np.array([r[0] for r in rows], dtype=float)
        A = np.array([r[1] for r in rows], dtype=int)
        R = np.array([r[2] for r in rows], dtype=float)
        X2 = np.array([r[3] for r in rows], dtype=float)
        D = np.array([r[4] for r in rows], dtype=float)
        return X, A, R, X2, D

    def __len__(self) -> int:
        return len(self.data)


class Agent:
    """Обёртка над сетью: выбор хода, память об опыте, шаг обучения."""

    def __init__(
        self,
        net: QNet,
        gamma: float = 1.0,
        batch_size: int = 64,
        sync_every: int = 200,
        buffer_capacity: int = 50_000,
        seed: int = 0,
    ) -> None:
        self.net = net
        # Целевая сеть: копия весов, которая обновляется редко (раз в sync_every
        # шагов). Считает только цель TD, поэтому «убегать» от неё не может.
        self.target = QNet(net.n_in, net.n_hidden, net.n_out, seed=seed)
        self.target.copy_weights_from(net)
        self.gamma = gamma
        self.batch_size = batch_size
        self.sync_every = sync_every
        self.buffer = ReplayBuffer(buffer_capacity, seed=seed)
        self.updates = 0
        self.rng = np.random.default_rng(seed + 1)

    # --- выбор хода (пропуск) ---------------------------------------------

    def masked_q(self, obs):
        """Q по всем девяти клеткам, у занятых — -inf. Возвращает (9,)."""
        # TODO: ваш код.
        #   q = self.net.q_values(obs)
        #   занятые клетки — те, где obs[i] != 0; им ставим -np.inf
        raise NotImplementedError("agent.py: masked_q не написан")

    def choose_action(self, obs, legal, eps: float = 0.0) -> int:
        """ε-жадный выбор: с вероятностью eps — случайный легальный ход,
        иначе argmax по замаскированным Q (при равных Q — первый по индексу).

        obs — наблюдение (9,), legal — список свободных клеток.
        """
        # TODO: ваш код. Случайность берите из self.rng — иначе сид не сойдётся.
        raise NotImplementedError("agent.py: choose_action не написан")

    def remember(self, obs, action, reward, next_obs, done) -> None:
        """Положить переход в буфер (готово)."""
        self.buffer.push(obs, action, reward, next_obs, done)

    # --- цель TD (пропуск) ------------------------------------------------

    def td_targets(self, R, X2, D):
        """Цель TD для батча: y = r − γ · (1 − done) · max Q_target(s', ·) с маской.

        Минус — потому что в следующей позиции ходит противник, а его ценность
        для нас отрицательна (игра с нулевой суммой). Разбор — в шапке файла.

        R: (B,) награды, X2: (B, 9) следующие наблюдения, D: (B,) флаги done.
        Возвращает (B,) — по одному числу на переход.
        """
        # TODO: ваш код.
        #   q2 = self.target.q_batch(X2); занятые клетки в X2 → -inf
        #   nxt = q2.max(axis=1); где максимум не число (пустой список
        #   легальных) — подставить 0
        #   y = R - gamma * (1 - D) * nxt
        raise NotImplementedError("agent.py: td_targets не написан")

    # --- шаг обучения (пропуск) -------------------------------------------

    def update(self):
        """Один шаг обучения на случайном батче из буфера.

        Возвращает loss или None, если в буфере ещё меньше batch_size
        переходов. Раз в sync_every шагов копирует веса в целевую сеть.
        """
        # TODO: ваш код.
        #   X, A, R, X2, D = self.buffer.sample(self.batch_size)
        #   Y = self.td_targets(R, X2, D)
        #   цель для сети — копия Q, в которой в столбце A стоит Y,
        #   в остальных столбцах текущее предсказание (иначе сеть тянет
        #   все девять выходов к цели сразу)
        raise NotImplementedError("agent.py: update не написан")
