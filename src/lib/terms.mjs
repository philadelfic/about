/**
 * Разбор понятий: блоки курса и порядок терминов.
 *
 * Термин — запись коллекции `terms` (один файл = одна страница). Группа задаётся
 * во frontmatter полем `group`, порядок внутри группы — полем `order`.
 */

export const TERM_GROUPS = [
  { key: 'osnovy', ru: 'Основы: агент, среда, награда', en: 'Foundations: agent, environment, reward' },
  { key: 'ocenivanie', ru: 'Оценивание: V, Q, TD', en: 'Evaluation: V, Q, TD' },
  { key: 'bandity', ru: 'Многорукий бандит', en: 'Multi-armed bandit' },
  { key: 'strategii', ru: 'Стратегии и турниры', en: 'Strategies and tournaments' },
  { key: 'glubokoe', ru: 'Глубокое обучение с подкреплением', en: 'Deep reinforcement learning' },
  { key: 'izmereniya', ru: 'Измерения и статистика', en: 'Measurements and statistics' },
  { key: 'agenty', ru: 'Агентные системы: рой и субагент', en: 'Agent systems: swarm and subagent' },
  { key: 'tipy', ru: 'Типы обучения в ML', en: 'Types of learning in ML' },
];

/** Подпись группы на языке страницы. */
export const termGroupLabel = (key, lang) => TERM_GROUPS.find((g) => g.key === key)?.[lang] ?? key;

/** Порядок групп в списке. */
export const termGroupOrder = (key) => {
  const index = TERM_GROUPS.findIndex((g) => g.key === key);
  return index === -1 ? TERM_GROUPS.length : index;
};

/** Порядок внутри группы: сначала `order`, при равенстве — по имени файла. */
export const termOrder = (item) => item.data.order;

/** Слаг адреса: 'td-oshibka' из имени файла. */
export const termSlug = (id) => id.replace(/^en\//, '');
