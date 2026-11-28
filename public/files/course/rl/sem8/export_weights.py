# Экспорт весов в weights.bin (файл 9 из 9, блок 4 плана, Си-нить).
#
# float32, little-endian -- формат для Си-интерфейса: программа на Си сама делает
# forward pass (y = W@x + b, relu, argmax по легальным ходам). Формат фиксирован:
#
#   ЗАГОЛОВОК (12 байт):
#     magic    4 байта  b'CRLW'
#     version  uint32   1
#     n_layers uint32   8
#   ЗАПИСЬ СЛОЯ (повторяется n_layers раз, в порядке регистрации модулей):
#     name_len uint16                 длина имени в байтах (utf-8)
#     name     name_len байт          'conv1.weight', 'conv1.bias', ...
#     ndim     uint32                 число осей
#     dims     ndim x uint32          форма по осям PyTorch:
#                                     conv -- (out, in, kh, kw), linear -- (out, in)
#     data     prod(dims) x float32   значения, C-порядок (строка за строкой),
#                                      little-endian
#
#   ПОРЯДОК СЛОЁВ: conv1.weight, conv1.bias, conv2.weight, conv2.bias,
#   fc1.weight, fc1.bias, fc2.weight, fc2.bias (итого 54 600 значений float32).
#
#   РЕЦЕПТ FORWARD НА СИ (вход x: 14x8x8 float32):
#     1) conv1: 16 карт 8x8, ядро 3x3, рамка 1, затем relu;
#     2) conv2: 16 карт 8x8, ядро 3x3, рамка 1, затем relu;
#     3) вытянуть 16x8x8 = 1024 значения в вектор (канал за каналом,
#        в канале -- строка за строкой; тот же порядок, в каком лежит fc1.weight);
#     4) fc1: 8 чисел, затем relu; fc2: 4672 чисел;
#     5) 4672 = 64 клетки-источника x 73 плоскости; нелегальные ходы заглушить
#        -inf, argmax берёт ПЕРВЫЙ максимум по индексу (правило tie-break).

import struct

import numpy as np

MAGIC = b"CRLW"
VERSION = 1
LAYER_NAMES = ("conv1.weight", "conv1.bias", "conv2.weight", "conv2.bias",
               "fc1.weight", "fc1.bias", "fc2.weight", "fc2.bias")


# Записать веса ChessNet в weights.bin (см. формат в шапке файла).
def export(net, path):
    params = dict(net.named_parameters())
    with open(path, "wb") as fh:
        fh.write(MAGIC)
        fh.write(struct.pack("<II", VERSION, len(LAYER_NAMES)))
        for name in LAYER_NAMES:
            arr = np.ascontiguousarray(
                params[name].detach().cpu().numpy(), dtype="<f4")
            name_bytes = name.encode("utf-8")
            fh.write(struct.pack("<H", len(name_bytes)))
            fh.write(name_bytes)
            fh.write(struct.pack("<I", arr.ndim))
            fh.write(struct.pack(f"<{arr.ndim}I", *arr.shape))
            fh.write(arr.tobytes())
    return sum(params[n].numel() for n in LAYER_NAMES)


# Обратное чтение: dict имя -> numpy-массив (проверка roundtrip в selftest;
# Си-студенту удобно сверить свои значения через этот же файл).
def read_weights(path):
    params = {}
    with open(path, "rb") as fh:
        magic = fh.read(4)
        if magic != MAGIC:
            raise ValueError(f"не weights.bin: magic {magic!r}")
        version, n_layers = struct.unpack("<II", fh.read(8))
        if version != VERSION:
            raise ValueError(f"неизвестная версия формата: {version}")
        for _ in range(n_layers):
            (name_len,) = struct.unpack("<H", fh.read(2))
            name = fh.read(name_len).decode("utf-8")
            (ndim,) = struct.unpack("<I", fh.read(4))
            shape = struct.unpack(f"<{ndim}I", fh.read(4 * ndim))
            count = 1
            for d in shape:
                count *= d
            params[name] = np.frombuffer(fh.read(4 * count), dtype="<f4").reshape(shape)
    return params
