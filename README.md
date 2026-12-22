# about — портал Олега Орловского

Личный портал: коротко о себе, продукты, материалы для студентов (курс «Обучение с подкреплением», МАИ). Статический сайт на Astro 5 (SSG) + markdown; формулы — KaTeX. Русский — в корне, английский — под `/en/`. Публичный адрес — https://philadelfic.github.io/about/ (GitHub Pages; сборка и деплой — `.github/workflows/deploy.yml`).

## Раскладка

Один проект — один репозиторий (`~/projects/about`), с 22.12.2026:

```
about/
├── src/, public/, scripts/, tests/   код и контент Astro; package.json, package-lock.json, astro.config.mjs — в корне
├── documents/                        КАНОН: «Портал — концепция и дизайн» (documents/README.md)
├── development-docs/                 рабочие документы: releases/<версия>/, process/project-structure.md
├── alternative-version/              статический прототип нового визуала (HTML+CSS, без сборки)
├── .github/workflows/                CI (ci.yml) и деплой GitHub Pages (deploy.yml)
├── README.md, AGENTS.md, .gitignore, .zcodeignore
└── dist/                             сборка `npm run build`; пока отслеживается в git (вопрос отдельного решения)
```

Ветки: одна постоянная — `main`; задача — `task/<задача>` с рабочей копией в `~/worktrees/about/<задача>/`. Выпущенная версия — тег; артефакты прогонов — в `~/artifacts/about/`. Папок `dev/`, `test/`, `main/` с 22.12.2026 нет; прежние папки — в архиве `~/backups/projects-old-structure-20261222/about/`. Полные правила — `development-docs/process/project-structure.md`.

## Прод

На appsrv — `~/docker/about-preview/docker-compose.yml`: контейнер `about-preview`, образ `about-preview-about-preview:pinned-20261222`, nginx (Alpine), сайт в `/usr/share/nginx/html/about`, порт `3040`; caddy `prev.phil` → `127.0.0.1:3040`. В образе на 22.12.2026 — сборка, байт в байт совпадающая со свежей сборкой `npm ci && npm run build` из исходников коммита `4c8614f` (метка `prod-20261222`, 607 файлов, 0 отличий) и с пересобранным `dist/` рабочей копии dev; отслеживаемый в git `dist/` коммита `4c8614f` устарел.

## Сборка и проверка

Node 22 (`~/.local/bin/node`), зависимости по `package-lock.json`:

```bash
npm ci
npm run check        # astro check
npm test             # node --test (tests/*.test.mjs)
npm run build        # astro build → dist/
npm run check:en     # scripts/check-en-translation.mjs
```

## Где что искать

| Что | Где |
|---|---|
| Канон (спека портала) | `documents/Портал-—-концепция-и-дизайн.md`, `documents/README.md` |
| Релизы | `development-docs/releases/index.md`, `development-docs/releases/<версия>/` |
| Правила раскладки | `development-docs/process/project-structure.md` |
| Прототип нового визуала | `alternative-version/README.md` |
| CI и деплой | `.github/workflows/ci.yml`, `.github/workflows/deploy.yml` |
| Контент курса | `src/content/` (topics, seminars, homework, labs, terms, results, releases) |
| Материалы занятия | `public/files/course/rl/`, `public/img/course/rl/` |
| Тесты | `tests/*.test.mjs` |

## Правила

- Ссылки внутри сайта — только через `withBase()` (`src/data/site.ts`): публичный путь учитывает `base` (`/about`).
- Репозиторий публичный: перед публикацией — скан на личные данные и секреты (e-mail, IP, токены, внутренние домены). Код доступа к материалам курса в репозитории не хранится — только хэш (`scripts/gate-hash.mjs`).
- Канон — последний коммит `documents/`; Outline и заметки SB после переноса — копия, а не источник.
- Рабочее — `development-docs/releases/<версия>/`. Разовое — `~/artifacts/about/<тема>-<ГГГГММДД>/`.
- Секреты — только из окружения; `.env` — вне git.
