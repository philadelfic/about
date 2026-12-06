import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

/** Темы курса: теория и вопросы-ответы. Добавляем по мере прохождения. */
const topics = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/topics' }),
  schema: z.object({
    number: z.number(),
    title: z.string(),
    summary: z.string(),
    date: z.string().optional(),
    /** Что разбирали на лекции — короткие тезисы-ориентиры. */
    covered: z.array(z.string()).default([]),
    /** Лекции, которые закрывает тема: номер, дата и что разбирали. */
    lectures: z
      .array(
        z.object({
          number: z.number(),
          date: z.string().optional(),
          covered: z.array(z.string()).default([]),
        })
      )
      .default([]),
    /** Вопросы и ответы по теме. */
    qa: z.array(z.object({ q: z.string(), a: z.string() })).default([]),
    /** Терминология темы — списком в конце. */
    terms: z.array(z.object({ term: z.string(), definition: z.string() })).default([]),
    /** Ссылки на материалы темы (слайды, конспекты) — появляются, когда есть. */
    lecture: z.array(z.object({ title: z.string(), href: z.string().optional() })).default([]),
    /**
     * Пресет мини-симулятора: 'l2' — две панели (детерминированный лабиринт и холодильник),
     * 'l3' — одна панель лабиринта со сносами 0,8 / 0,1 / 0,1. Поле отсутствует — панелей нет.
     */
    simulator: z.enum(['l2', 'l3']).optional(),
  }),
});

/** Домашние задания. */
const homework = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/homework' }),
  schema: z.object({
    title: z.string(),
    summary: z.string().default(''),
    due: z.string().optional(),
    topic: z.number().optional(),
    /** Номер лекции, к которой относится задание (может отличаться от номера темы). */
    lecture: z.number().optional(),
    /** Номер семинара, если задание выдано на занятии (тогда ярлык лекции не ставим). */
    seminar: z.number().optional(),
    /** Заглушка на старом адресе: в списках не показывается, по прямой ссылке открывается. */
    draft: z.boolean().default(false),
  }),
});

/** Лабораторные работы курса: условие, сроки и файлы. */
const labs = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/labs' }),
  schema: z.object({
    number: z.number(),
    title: z.string(),
    summary: z.string().default(''),
    /** Срок сдачи. */
    due: z.string().optional(),
    /** Номер семинара, на котором выдана работа. */
    seminar: z.number().optional(),
    /** Номер темы, к которой относится работа. */
    topic: z.number().optional(),
    /** Работа уже выдана студентам: невыданные в списках не показываем. */
    issued: z.boolean().default(true),
    /** Заготовка формата — не показывается на сайте. */
    draft: z.boolean().default(false),
  }),
});

/** Семинарские занятия. */
const seminars = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/seminars' }),
  schema: z.object({
    number: z.number(),
    title: z.string(),
    summary: z.string(),
    date: z.string().optional(),
    /** Что разбирали на занятии — короткие тезисы-ориентиры. */
    covered: z.array(z.string()).default([]),
    /** Задачи для проверки понимания; group — группа занятия (А / Б), пусто — задача общая для обеих групп; ответ показываем, когда он есть. */
    /** Пока занятие не прошло — ответы к задачам не выкладываем. */
    answersHidden: z.boolean().default(false),
    tasks: z
      .array(
        z.object({
          group: z.string().default(''),
          title: z.string(),
          text: z.string(),
          answer: z.string().optional(),
        })
      )
      .default([]),
    /** Рубежный контроль: вопросы по вариантам занятия; группа А / Б, пусто — вопрос общий. */
    quiz: z
      .array(
        z.object({
          group: z.string().default(''),
          title: z.string(),
          text: z.string(),
          options: z.array(z.string()).default([]),
          answer: z.string().optional(),
        })
      )
      .default([]),
    /** Задание занятия: что сделать и где взять файлы; полное условие — на странице домашнего задания. */
    assignment: z
      .object({
        title: z.string().default('Задание'),
        /** Короткое «что сделать» — обычным текстом, без разметки. */
        text: z.string().default(''),
        files: z.array(z.object({ title: z.string(), href: z.string() })).default([]),
        due: z.string().optional(),
        homework: z.object({ title: z.string(), href: z.string() }).optional(),
      })
      .optional(),
    materials: z.array(z.object({ title: z.string(), href: z.string().optional() })).default([]),
    /** Заготовка формата — не показывается на сайте. */
    draft: z.boolean().default(false),
  }),
});

/** Одна строка результатов: студент, зачёт/незачёт и темы, которые стоит повторить. */
const resultRow = z.object({
  student: z.string(),
  status: z.enum(['зачёт', 'незачёт']),
  /** Разделы портала, где это разобрано подробнее (путь без base, можно с якорем). */
  links: z.array(z.object({ title: z.string(), href: z.string() })).default([]),
});

/** Результаты заданий занятий: проверка одна на занятие, группы — на странице переключателем. */
const results = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/results' }),
  schema: z.object({
    number: z.number(),
    title: z.string(),
    summary: z.string().default(''),
    /** Группы, у которых прошла проверка; порядок — как в файле (сначала гр.1). */
    groups: z
      .array(
        z.object({
          /** Название группы, как в расписании; оно же на кнопке переключателя. */
          name: z.string(),
          /** Дата занятия этой группы. */
          date: z.string().optional(),
          /** Строки читают по алфавиту, а не по баллам. */
          rows: z.array(resultRow).default([]),
        })
      )
      .default([]),
    /** Заготовка формата — не показывается на сайте. */
    draft: z.boolean().default(false),
  }),
});

/**
 * Продукты: карточка на витрине «Проекты» и страница продукта.
 * kind: repo — продукт с публичным репозиторием; announcement — только анонс.
 */
const projects = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/projects' }),
  schema: z.object({
    title: z.string(),
    slug: z.string(),
    kind: z.enum(['repo', 'announcement']).default('repo'),
    /** Ссылка на публичный репозиторий (если он есть). */
    repo: z.string().optional(),
    stack: z.array(z.string()).default([]),
    /** Стек для английского зеркала; не задан — берётся stack. */
    stackEn: z.array(z.string()).optional(),
    /** Порядок карточек на витрине: меньше — выше. */
    order: z.number().default(100),
    /** Три абзаца карточки — почему продукт нужен. */
    idea: z.string(),
    ideaEn: z.string(),
    why: z.string(),
    whyEn: z.string(),
    how: z.string(),
    howEn: z.string(),
    /** Анонс: что планируется (у анонса версий нет). */
    roadmap: z.array(z.object({ text: z.string(), textEn: z.string() })).default([]),
    /** Дополнительные блоки страницы продукта: заголовок и пункты списка. */
    sections: z
      .array(
        z.object({
          title: z.string(),
          titleEn: z.string(),
          items: z.array(z.object({ text: z.string(), textEn: z.string() })).default([]),
        })
      )
      .default([]),
    /** Дополнительные ссылки: релизы, пост в канале, сайт. */
    links: z
      .array(z.object({ title: z.string(), titleEn: z.string().optional(), href: z.string() }))
      .default([]),
    draft: z.boolean().default(false),
  }),
});

/**
 * Релизы продуктов: имя файла — <проект>-<версия>.<язык>.md, тело файла — большой текст релиза.
 * Тело может быть пустым: тогда в ленте остаётся строка «что нового» и ссылка на GitHub.
 */
const releases = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/releases' }),
  schema: z.object({
    project: z.string(),
    version: z.string(),
    lang: z.enum(['ru', 'en']).default('ru'),
    date: z.string(),
    title: z.string(),
    summary: z.string(),
    cover: z.string().optional(),
    github: z.string().optional(),
    post: z.string().optional(),
    draft: z.boolean().default(false),
  }),
});

/**
 * Разбор понятий: один термин — одна страница. Короткая строка «по-простому»,
 * тело с объяснением, «частая путаница» и ссылки «где в курсе».
 * Группы — блоки курса (основы, оценивание, бандиты, глубокое RL, измерения)
 * и отдельный блок «Агентные системы».
 */
const terms = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/terms' }),
  schema: z.object({
    title: z.string(),
    group: z.enum(['osnovy', 'ocenivanie', 'bandity', 'strategii', 'glubokoe', 'izmereniya', 'agenty', 'tipy']),
    order: z.number().default(100),
    /** Одна строка «по-простому» — для списка и для шапки страницы. */
    short: z.string(),
    /** Частая путаница: с чем этот термин обычно смешивают. */
    confusion: z.string().optional(),
    /** Где это разобрано в курсе. */
    where: z.array(z.object({ title: z.string(), href: z.string() })).default([]),
    draft: z.boolean().default(false),
  }),
});

export const collections = { topics, homework, labs, seminars, results, terms, projects, releases };
