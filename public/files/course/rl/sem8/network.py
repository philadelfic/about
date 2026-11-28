# ChessNet: 8x8x14 -> 4672 Q-значений (файл 2 из 9, читается вторым).
#
# Заменяет таблицу из сапёра: было self.table[(s, a)] -- стало self.net(state).
# Две свёртки + два полносвязных слоя, ~50 тыс. параметров (Каноническая
# спецификация); точное число печатает `python chess_rl.py --selftest`
# (метка плана «нужно посчитать: фактическое число параметров ChessNet»).
#
# Размер подобран под бюджет ~50k: выходной слой 8x4672 сам весит ~42k,
# поэтому скрытый слой узкий. Учим принцип, не чемпионат -- CPU ноутбука.

import torch
import torch.nn as nn

INPUT_CHANNELS = 14                                                             # 12 фигур + чей ход + права рокировки
BOARD_SIZE = 8
OUTPUT_SIZE = 64 * 73                                                           # 4672: клетки-источники x плоскости хода (AlphaZero)


# Вход (N, 14, 8, 8) -> выход (N, 4672): по одному Q на каждый ход.
# conv1: 14 -> 16 карт 8x8, ядро 3x3, рамка 1 (2 032 параметра)
# conv2: 16 -> 16 карт 8x8, ядро 3x3, рамка 1 (2 320)
# fc1:   1024 -> 8, relu   (8 200)
# fc2:     8 -> 4672       (42 048)
class ChessNet(nn.Module):
    def __init__(self):
        super().__init__()
        self.conv1 = nn.Conv2d(INPUT_CHANNELS, 16, kernel_size=3, padding=1)
        self.conv2 = nn.Conv2d(16, 16, kernel_size=3, padding=1)
        self.fc1 = nn.Linear(16 * BOARD_SIZE * BOARD_SIZE, 8)
        self.fc2 = nn.Linear(8, OUTPUT_SIZE)

    def forward(self, x):
        x = torch.relu(self.conv1(x))
        x = torch.relu(self.conv2(x))
        x = x.flatten(1)                                                        # (N, 16*8*8) = (N, 1024): плоскость за плоскостью
        x = torch.relu(self.fc1(x))
        return self.fc2(x)                                                      # Q-значения ВСЕХ ходов сразу: один проход сети


# Точное число обучаемых параметров (для протокола и слайда).
def count_parameters(net):
    return sum(p.numel() for p in net.parameters())


# Обнулить все параметры: необученная сеть выдаёт одинаковые Q на все ходы,
# argmax берёт первый легальный ход по индексу (правило tie-break из спеки).
# Поэтому нулевая сеть играет детерминированно -- базовая точка разминки
# воспроизводима.
def zero_weights(net):
    with torch.no_grad():
        for p in net.parameters():
            p.zero_()
