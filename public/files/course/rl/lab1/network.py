"""Сеть вместо Q-таблицы: вход 9 (клетки), выход 9 (ценность каждой клетки).

ЗАГОТОВКА С ПРОПУСКАМИ. Готово то, что не про обучение: форма параметров,
прямой проход, сохранение и загрузка. Пропущено главное — обратный проход
и шаг оптимизатора (`train_step`).

Интерфейс менять можно: это ваш код. Но тогда поправьте вызовы в agent.py,
train.py и eval.py и объявите в отчёте, с каким интерфейсом работает сеть.

Что должно получиться
---------------------
Полносвязная сеть 9 → hidden → 9. Формы параметров:

    W1: (hidden, 9)   b1: (hidden,)
    W2: (9, hidden)   b2: (9,)

Прямой проход:   H = relu(X @ W1.T + b1);  Q = H @ W2.T + b2
Функция потерь:  L = mean((Q - Y)²), где Y — цель TD для выбранного хода
Обратный проход:
    dQ  = 2 (Q - Y) / B
    dW2 = dQ.T @ H,          db2 = dQ.sum(по батчу)
    dH  = dQ @ W2
    dZ1 = dH * (Z1 > 0)      # производная relu
    dW1 = dZ1.T @ X,         db1 = dZ1.sum(по батчу)
Шаг: Adam (β1 = 0,9, β2 = 0,999, ε = 1e-8) или SGD — что выбрали, объявить
в отчёте. Скорость обучения — тоже ваш выбор.

Зачем relu и сколько нужно слоёв — семинар 8, разделы «Что такое нейросеть»
и «Слой, перцептрон, глубина». Один слой крестики тоже выучит, но вопрос
«почему у вас столько слоёв» на приёмке задают.
"""

from __future__ import annotations

import numpy as np


class QNet:
    """Q(s, ·) как сеть: одна строка наблюдения на входе, девять чисел на выходе."""

    def __init__(
        self,
        n_in: int = 9,
        n_hidden: int = 32,
        n_out: int = 9,
        seed: int = 0,
        lr: float = 1e-3,
    ) -> None:
        self.n_in, self.n_hidden, self.n_out = n_in, n_hidden, n_out
        self.lr = lr
        rng = np.random.default_rng(seed)
        # Инициализация He: разброс ~ sqrt(2 / n_in) держит масштаб активаций.
        self.params = {
            "W1": rng.normal(0.0, np.sqrt(2.0 / n_in), size=(n_hidden, n_in)),
            "b1": np.zeros(n_hidden),
            "W2": rng.normal(0.0, np.sqrt(2.0 / n_hidden), size=(n_out, n_hidden)),
            "b2": np.zeros(n_out),
        }
        # Моментные буферы Adam: первый и второй момент по каждому параметру.
        self._m = {k: np.zeros_like(v) for k, v in self.params.items()}
        self._v = {k: np.zeros_like(v) for k, v in self.params.items()}
        self._t = 0  # номер шага Adam

    # --- прямой проход (готов) -------------------------------------------

    def forward(self, X):
        """X: (B, 9) → Q: (B, 9) и кэш для обратного прохода."""
        p = self.params
        Z1 = X @ p["W1"].T + p["b1"]
        H = np.maximum(Z1, 0.0)
        Q = H @ p["W2"].T + p["b2"]
        return Q, (X, Z1, H)

    def q_batch(self, X):
        """Q для батча наблюдений: X (B, 9) → (B, 9)."""
        X = np.atleast_2d(np.asarray(X, dtype=float))
        return self.forward(X)[0]

    def q_values(self, obs):
        """Q для одного наблюдения: obs (9,) → (9,)."""
        return self.forward(np.asarray(obs, dtype=float)[None, :])[0][0]

    # --- обучение (пропуск) ----------------------------------------------

    def train_step(self, X, Y):
        """Один шаг обучения по MSE. Возвращает loss (число).

        X: (B, 9) — наблюдения батча;
        Y: (B, 9) — цели только в столбце сделанного хода, в остальных
           столбцах стоит текущее предсказание (иначе сеть будет тянуть
           к нулю все девять выходов сразу).
        """
        # TODO: ваш код. Порядок действий и формулы — в шапке файла:
        #   1) Q, (X_, Z1, H) = self.forward(X)
        #   2) diff = Q - Y; loss = mean(diff ** 2); dQ = 2 * diff / B
        #   3) обратный проход до dW1, db1, dW2, db2
        #   4) шаг Adam: self._t += 1; m, v по каждому параметру
        raise NotImplementedError("network.py: train_step не написан")

    # --- целевая сеть, сохранение (готово) -------------------------------

    def copy_weights_from(self, other: "QNet") -> None:
        """Скопировать веса другой сети — так обновляют целевую сеть."""
        for k in self.params:
            self.params[k] = other.params[k].copy()

    def save(self, path) -> None:
        """Сохранить веса в .npz (np.load прочитает без вашего класса)."""
        np.savez(path, **self.params, n_hidden=np.array(self.n_hidden))

    @classmethod
    def load(cls, path, lr: float = 1e-3) -> "QNet":
        """Загрузить веса, сохранённые save()."""
        data = np.load(path)
        net = cls(n_hidden=int(data["n_hidden"]), lr=lr)
        for k in net.params:
            net.params[k] = data[k].astype(float)
        return net
