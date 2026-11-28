# DQNAgent: выбор хода и TD-обучение сети (файл 5 из 9, ЯДРО, блок 2.1 плана).
#
# Здесь стоит главная строка пары: было self.table[(s, a)] -- стало self.net(state).
# Формула TD-цели та же, что на сапёре: y = r + gamma * max Q(s', легальные),
# только «ожидали» считает сеть, а не словарь.
#
# Почему в цели НЕ нужен минус, хотя в s' ходит противник: Q(s', .) -- ценности
# С ТОЧКИ ЗРЕНИЯ противника (13-й канал «чей ход» это кодирует), его лучший ход
# и так является худшим для нас, знак минус уже внутри его Q-значений.
#
# Опоры стабильности (Каноническая спецификация): буфер опыта 100 000 шагов,
# целевая сеть -- жёсткая копия, обновление каждые 500 шагов среды,
# epsilon 0.3 -> 0.01 за 100 000 партий, gamma = 0.99 (решение О. 19.11.2026;
# в сапёре была gamma = 1 -- там эпизод короткий).

import random

import numpy as np
import torch

from env import N_ACTIONS, index_to_move, legal_mask, legal_indices, observation
from network import ChessNet
from replay import ReplayBuffer


# Индекс лучшего хода жадно: max Q по ЛЕГАЛЬНЫМ ходам.
# Нелегальные ходы глушатся -inf; при равных Q np.argmax берёт ПЕРВЫЙ
# легальный по индексу -- то же правило tie-break, что на 4-й практике.
# Именно поэтому нулевая сеть (все Q равны) играет детерминированно.
def greedy_index(net, board):
    mask = legal_mask(board)
    with torch.no_grad():
        q = net(torch.from_numpy(observation(board)).unsqueeze(0))[0].numpy()
    q[mask == 0.0] = -np.inf
    return int(np.argmax(q))


# Сеть + целевая сеть + буфер + epsilon-жадная стратегия.
class DQNAgent:
    GAMMA = 0.99                                                                # решение О. 19.11.2026 (в сапёре было 1)
    TARGET_SYNC_STEPS = 500                                                     # шагов среды между копиями весов в целевую сеть
    EPS_START = 0.3                                                             # epsilon в начале
    EPS_END = 0.01                                                              # epsilon в конце
    EPS_GAMES = 100_000                                                         # за столько партий epsilon спускается до EPS_END
    BATCH = 64                                                                  # размер батча обучения
    LR = 1e-4                                                                   # шаг обучения Adam (гиперпараметр, не из спеки)
    WARMUP_STEPS = 1000                                                         # сначала наполняем буфер, потом начинаем учиться

    def __init__(self, seed=0):
        # фиксированный seed: одинаковое начальное приближение весов, одинаковая
        # последовательность epsilon-случайных ходов и выборки батчей --
        # прогон воспроизводим (детерминизм, Каноническая спецификация)
        torch.manual_seed(seed)
        self.net = ChessNet()
        self.target = ChessNet()
        self.target.load_state_dict(self.net.state_dict())
        self.target.eval()                                                      # целевая сеть только оценивает, не учится
        self.optimizer = torch.optim.Adam(self.net.parameters(), lr=self.LR)
        self.buffer = ReplayBuffer()
        self.rng = random.Random(seed)                                          # epsilon-случайные ходы
        self.np_rng = np.random.default_rng(seed)                               # выбор батчей из буфера
        self.env_steps = 0                                                      # счётчик шагов среды (для синхронизации целевой сети)
        self.seed = seed                                                        # сохраняем для чекпоинта

    # Линейный спуск 0.3 -> 0.01 за 100 000 партий, дальше 0.01.
    def epsilon(self, games_done):
        frac = min(games_done / self.EPS_GAMES, 1.0)
        return self.EPS_START + (self.EPS_END - self.EPS_START) * frac

    # epsilon-жадный выбор хода: с вероятностью epsilon -- случайный легальный,
    # иначе -- жадный (greedy_index). Возвращает (ход, его индекс 0..4671).
    def choose(self, board, epsilon):
        if self.rng.random() < epsilon:
            idx = int(self.rng.choice(legal_indices(board)))
        else:
            idx = greedy_index(self.net, board)
        return index_to_move(board, idx), idx

    # Один шаг обучения по случайному батчу буфера; возвращает loss или None.
    # Цель: y = r + gamma * max Q_целевая(s', легальные); у финальных шагов
    # цели нет -- y = r. Шаг спуска -- на квадрат скобки (y - Q(s, a)):
    # «ожидали минус получили», как на сапёре.
    def learn(self):
        if self.buffer.size < max(self.WARMUP_STEPS, self.BATCH):
            return None
        s, a, r, s2, done, next_legal = self.buffer.sample(self.BATCH, self.np_rng)
        s = torch.from_numpy(s)
        s2 = torch.from_numpy(s2)
        a = torch.from_numpy(a)
        r = torch.from_numpy(r)
        done = torch.from_numpy(done)

        # Q(s, a): один проход сети на весь батч, забираем столбец выбранных ходов
        q_sa = self.net(s).gather(1, a.view(-1, 1)).squeeze(1)

        with torch.no_grad():
            q_next = self.target(s2)
            illegal = torch.ones_like(q_next, dtype=torch.bool)
            for i, legal in enumerate(next_legal):
                if legal is not None and len(legal):
                    illegal[i, torch.from_numpy(legal)] = False
            q_next[illegal] = -float("inf")                                     # маска нелегальных ходов в цели
            max_q = q_next.max(dim=1).values
            # у финальных шагов (done=1) цели нет; иначе -inf * 0 дал бы NaN
            max_q = torch.where(done.bool(), torch.zeros_like(max_q), max_q)
            y = r + self.GAMMA * max_q

        loss = torch.nn.functional.mse_loss(q_sa, y)
        self.optimizer.zero_grad()
        loss.backward()
        self.optimizer.step()
        return float(loss.item())

    # Жёсткая копия весов в целевую сеть (каждые 500 шагов среды).
    def sync_target(self):
        self.target.load_state_dict(self.net.state_dict())

    # Чекпоинт checkpoint_NNNNN.pt: обе сети, оптимизатор, счётчики.
    def save(self, path, games):
        torch.save({
            "net": self.net.state_dict(),
            "target": self.target.state_dict(),
            "optimizer": self.optimizer.state_dict(),
            "env_steps": self.env_steps,
            "games": games,
            "seed": self.seed,
        }, path)

    # Загрузить чекпоинт; возвращает число обученных партий из него.
    def load(self, path):
        state = torch.load(path, map_location="cpu")
        self.net.load_state_dict(state["net"])
        self.target.load_state_dict(state["target"])
        self.optimizer.load_state_dict(state["optimizer"])
        self.env_steps = state["env_steps"]
        return state["games"]
