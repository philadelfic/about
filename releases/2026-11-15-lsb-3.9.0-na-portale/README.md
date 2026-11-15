# Страница релиза LSB 3.9.0 на портале — 2026-11-15

## Что вышло

Страница релиза LLM Second Brain 3.9.0 «Слот на операцию» — RU и EN, с телом (полные ноты релиза, а не только строка в ленте).

- RU: `src/content/releases/lsb-3.9.0.ru.md`, заголовок «Слот на операцию: операция как первичная сущность».
- EN: `src/content/releases/lsb-3.9.0.en.md`, «A slot per operation: the operation as the primary entity».
- Ссылки в шапке страницы: GitHub Release `v3.9.0`, канал в Telegram.
- Обложка не поставлена: картинка релиза осталась в чате, на диске её нет; когда файл будет в `~/open-terminal/`, добавляется как `public/img/projects/llm-second-brain/3.9.0.webp` и поле `cover` в обоих файлах (одним коммитом, без пере-сборки веток).

## Коммиты

| Ветка | Коммит | Что |
|---|---|---|
| dev | `d995ed5` | две страницы релиза (94 строки) |
| test | `d995ed5` | merge dev (ff) |
| main | `5fd83f0` | снимок через `read-tree --reset -u dev` |

## Проверки

- `npm run check` — чисто; `npm test` — **28 pass / 0 fail**; `npm run build` — **63 страницы** (было 55).
- Actions: `CI` на dev и test — success; `Deploy to GitHub Pages` на main — success (2026-11-15T20:50:05Z).
- Живой сайт: `https://philadelfic.github.io/about/projects/llm-second-brain/releases/3.9.0/` — HTTP 200, title «LLM Second Brain 3.9.0 — Олег Орловский».

## Что осталось

- Обложка (см. выше) — ждёт файла картинки.
- Прошлые релизы волны 3.5.0–3.8.1 отдельными страницами не заводились: на портале лента релизов LSB ведётся по значимым версиям.
