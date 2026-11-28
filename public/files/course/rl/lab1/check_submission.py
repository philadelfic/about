"""Формальная самопроверка комплекта лабораторной 1 (сетевой трек).

Проверяет не качество работы, а её комплектность: все ли файлы на месте,
есть ли в отчёте обязательные разделы, заполнен ли чек-лист, правильные ли
поля в run_log.jsonl и не осталось ли заглушек. Качество чисел оценивает
преподаватель.

Запуск из папки работы:

    python3 check_submission.py

Код возврата 0 — комплект формально полон, 1 — есть замечания.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

REQUIRED_FILES = [
    "env.py", "network.py", "agent.py", "train.py", "eval.py",
    "report.md", "checklist.md", "run_log.jsonl",
]

REQUIRED_REPORT_SECTIONS = [
    "постановка",
    "сеть",
    "обучение",
    "кривая обучения",
    "сравнение с таблиц",
    "гиперпараметр",
    "критерий приёмки",
    "выводы",
    "воспроизводимость",
]

LOG_FIELDS = ["point_id", "games", "seed", "opponent", "wins", "draws", "losses",
              "win_rate", "score_rate", "ckpt", "command"]

PLACEHOLDER = re.compile(r"<\.\.\.>|<заполните>|<число>|<\.\.\.", re.IGNORECASE)


def ok(message: str) -> bool:
    print(f"  ✅ {message}")
    return True


def bad(message: str) -> bool:
    print(f"  ❌ {message}")
    return False


def check_files(root: Path) -> bool:
    print("Файлы комплекта:")
    good = True
    for name in REQUIRED_FILES:
        path = root / name
        good &= ok(name) if path.is_file() else bad(f"{name} — нет")
    return good


def check_report(root: Path) -> bool:
    print("Отчёт (report.md):")
    path = root / "report.md"
    if not path.is_file():
        return bad("report.md — нет")
    text = path.read_text(encoding="utf-8")
    low = text.lower()
    good = True
    for section in REQUIRED_REPORT_SECTIONS:
        good &= ok(f"раздел «{section}»") if section in low else bad(f"раздел «{section}» — не найден")
    left = PLACEHOLDER.findall(text)
    if left:
        good &= bad(f"заглушек осталось: {len(left)} (первая — {left[0]!r})")
    else:
        good &= ok("заглушек не осталось")
    return good


def check_checklist(root: Path) -> bool:
    print("Чек-лист (checklist.md):")
    path = root / "checklist.md"
    if not path.is_file():
        return bad("checklist.md — нет")
    rows = [line for line in path.read_text(encoding="utf-8").splitlines() if line.strip().startswith("|")]
    # шапка таблицы и разделитель — не данные
    data = [r for r in rows[2:]]
    if not data:
        return bad("в чек-листе нет строк")
    empty = []
    for row in data:
        cells = [c.strip() for c in row.strip().strip("|").split("|")]
        if len(cells) < 3 or cells[2] in ("", "—", "-"):
            empty.append(cells[1][:40] if len(cells) > 1 else row[:40])
    if empty:
        return bad(f"не заполнено «где в отчёте» у {len(empty)} пунктов: {empty[:3]}")
    return ok(f"пунктов заполнено: {len(data)}")


def check_run_log(root: Path) -> bool:
    print("Лог (run_log.jsonl):")
    path = root / "run_log.jsonl"
    if not path.is_file():
        return bad("run_log.jsonl — нет")
    lines = [line for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    if not lines:
        return bad("лог пустой")
    good = True
    parsed = []
    for i, line in enumerate(lines, 1):
        try:
            row = json.loads(line)
        except json.JSONDecodeError as exc:
            good &= bad(f"строка {i}: не JSON ({exc.msg})")
            continue
        missing = [f for f in LOG_FIELDS if f not in row]
        if missing:
            good &= bad(f"строка {i}: нет полей {missing}")
            continue
        parsed.append(row)
    if not parsed:
        return good
    good &= ok(f"строк: {len(parsed)}, обязательные поля на месте")
    for row in parsed:
        total = row["wins"] + row["draws"] + row["losses"]
        if total != row["games"]:
            good &= bad(f"{row['point_id']}: победы+ничьи+поражения={total} ≠ партий {row['games']}")
        expect = round(row["wins"] / row["games"], 4) if row["games"] else 0
        if abs(expect - float(row["win_rate"])) > 0.002:
            good &= bad(f"{row['point_id']}: win_rate {row['win_rate']} не сходится с {expect}")
    evals = [r for r in parsed if r.get("opponent") == "random"]
    wrong_seed = [r["point_id"] for r in evals if int(r["seed"]) != 1042]
    if wrong_seed:
        good &= bad(f"оценка не с seed 1042: {wrong_seed[:3]}")
    else:
        good &= ok("все оценки против случайного — seed 1042" if evals else "строк оценки нет")
    return good


def check_criterion(root: Path) -> bool:
    """Критерий приёмки — по последней строке оценки с наибольшим числом партий."""
    print("Критерий приёмки (≥ 0,90 побед на 1 000 партиях, seed 1042):")
    path = root / "run_log.jsonl"
    if not path.is_file():
        return bad("run_log.jsonl — нет")
    best = None
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError:
            continue
        if row.get("opponent") == "random" and int(row.get("seed", 0)) == 1042:
            if best is None or int(row["games"]) >= int(best["games"]):
                best = row
    if best is None:
        return bad("нет строки оценки против случайного с seed 1042")
    rate = float(best["win_rate"])
    message = f"{best['point_id']}: {best['wins']} побед из {best['games']} — win rate {rate:.3f}"
    return ok(message + " — критерий выполнен") if rate >= 0.90 else bad(message + " — ниже 0,90")


def main() -> int:
    root = Path.cwd()
    print(f"Комплект: {root}\n")
    results = [
        check_files(root),
        check_report(root),
        check_checklist(root),
        check_run_log(root),
        check_criterion(root),
    ]
    print()
    if all(results):
        print("Итог: формально всё на месте. Числа и выводы проверяет преподаватель.")
        return 0
    print("Итог: есть замечания — работа к приёмке не готова.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
