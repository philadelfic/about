# ReplayBuffer: ring buffer на 100 000 последних шагов (файл 3 из 9, третий).
#
# Первая опора стабильности DQN: подряд идущие ходы одной партии скоррелированы,
# случайная выборка из буфера эту связь рвёт (вопрос блока 2.1 плана: «что сломается,
# если учиться на последних шагах подряд?» -- сеть выучила бы последовательность,
# а не игру).
#
# Храним наблюдения как uint8: все 14 каналов -- числа, кратные 1/8 (флаги 0/1,
# права рокировки 1.0/0.5/0.25/0.125), поэтому умножение на 8 укладывает их в байт
# без потерь. На 100 000 шагов это ~180 МБ вместо ~715 МБ float32 -- важно на
# ноутбуках студентов.

import numpy as np

SCALE = 8                                                                       # во сколько раз сжимаем наблюдение перед записью в буфер


# float-наблюдение (значения кратны 1/8) -> uint8 без потерь.
def encode_obs(obs):
    return np.rint(obs * SCALE).astype(np.uint8)


# Батч uint8 -> обратно float32 (значения / 8).
def decode_obs(states):
    return states.astype(np.float32) / SCALE


# Кольцевой буфер: новые шаги затирают самые старые.
# Хранит по шагу: s, a, r, s', флаг done и список легальных индексов s'
# -- маска нужна при вычислении max Q(s', .) в TD-цели (маскируем -inf).
class ReplayBuffer:
    def __init__(self, capacity=100_000, obs_shape=(14, 8, 8)):
        self.capacity = capacity
        self.states = np.zeros((capacity,) + obs_shape, dtype=np.uint8)
        self.actions = np.zeros(capacity, dtype=np.int64)
        self.rewards = np.zeros(capacity, dtype=np.float32)
        self.next_states = np.zeros((capacity,) + obs_shape, dtype=np.uint8)
        self.dones = np.zeros(capacity, dtype=np.float32)                       # 1.0 = эпизод кончился
        self.next_legal = [None] * capacity                                     # массив индексов легальных ходов s'
        self.pos = 0                                                            # куда писать следующий шаг
        self.size = 0                                                           # сколько шагов уже набрано (растёт до capacity)

    # Положить шаг; кольцо перезаписывает самые старые шаги.
    def add(self, state, action, reward, next_state, next_legal, done):
        p = self.pos
        self.states[p] = encode_obs(state)
        self.actions[p] = action
        self.rewards[p] = reward
        self.next_states[p] = encode_obs(next_state)
        self.dones[p] = 1.0 if done else 0.0
        self.next_legal[p] = next_legal
        self.pos = (p + 1) % self.capacity
        self.size = min(self.size + 1, self.capacity)

    # Случайный батч без возвращения внутри выборки.
    # rng -- numpy Generator с фиксированным seed'ом: выбор батчей
    # воспроизводим (детерминизм прогона, Каноническая спецификация).
    def sample(self, batch, rng):
        idx = rng.integers(0, self.size, size=batch)
        return (decode_obs(self.states[idx]),
                self.actions[idx],
                self.rewards[idx],
                decode_obs(self.next_states[idx]),
                self.dones[idx],
                [self.next_legal[i] for i in idx])
