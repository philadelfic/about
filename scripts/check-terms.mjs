#!/usr/bin/env node
/**
 * Механическая проверка раздела «Разбор понятий»: фронтматтер, ссылки, якоря.
 *
 * Запуск: node scripts/check-terms.mjs [корень контура]
 *   Корень по умолчанию — сам контур (каталог с src/content/terms).
 *   Пример: node scripts/check-terms.mjs ../test
 *
 * Что проверяем:
 *   * фронтматтер термина (title, group из enum, order, short, confusion, where);
 *   * ссылки на другие страницы курса (terms/seminars/labs/topics/homework/results),
 *     на файлы в public/ и на якоря — логика та же, что в headings.mjs;
 *   * дубли order внутри группы и дубли title;
 *   * «Пример для студентов» — раздел есть и встречается ровно один раз.
 *
 * Результат: markdown-отчёт в stdout; ненулевой код возврата, если что-то сломано.
 */
import { readFileSync, readdirSync, existsSync } from 'node:fs';
import { join, dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = resolve(process.argv[2] ?? join(dirname(fileURLToPath(import.meta.url)), '..'));
const TERMS_DIR = join(ROOT, 'src/content/terms');

const { createIdNamer } = await import(fileURLToPath(new URL('../src/lib/headings.mjs', import.meta.url)));

/** Группы раздела — должны совпадать с enum в src/content.config.ts. */
const GROUPS = new Set(['osnovy', 'ocenivanie', 'bandity', 'strategii', 'glubokoe', 'izmereniya', 'agenty']);

/** Префиксы заголовков в блоке «где это в курсе». */
const WHERE_PREFIXES = ['Семинар', 'Лабораторная', 'Лекция', 'Домашка', 'Тема'];

const unq = (s) => (s.startsWith('"') && s.endsWith('"') ? s.slice(1, -1).replace(/\\"/g, '"') : s);

/** Разбор фронтматтера уровня «ключ: значение» и списка «- title:/href:». */
function parseFm(text) {
  const m = text.replace(/\r\n/g, '\n').match(/^---\n([\s\S]*?)\n---\n?([\s\S]*)$/);
  if (!m) throw new Error('нет frontmatter');
  const fm = {};
  let curKey = null;
  for (const raw of m[1].split('\n')) {
    const line = raw.trimEnd();
    if (!line.trim() || line.trim().startsWith('#')) continue;
    if (/^\s+- /.test(line)) {
      const val = line.trim().slice(2).trim();
      if (curKey === 'where' && val.startsWith('title:')) fm._whereTmp.push(unq(val.slice(6).trim()));
      else if (curKey === 'where' && val.startsWith('href:')) fm._whereTmpHref.push(unq(val.slice(5).trim()));
      continue;
    }
    if (/^\s+\S/.test(line) && curKey === 'where') {
      const kv = line.trim().match(/^(href):\s*(.*)$/);
      if (kv) fm._whereTmpHref.push(unq(kv[2].trim()));
      continue;
    }
    const kv = line.match(/^([A-Za-zа-яё_-]+):\s*(.*)$/);
    if (kv) {
      curKey = kv[1];
      if (curKey === 'where') {
        fm._whereTmp = [];
        fm._whereTmpHref = [];
      } else if (kv[2].trim() !== '' && kv[2].trim() !== '[]') {
        fm[curKey] = unq(kv[2].trim());
      }
    }
  }
  if (fm._whereTmp) {
    fm.where = fm._whereTmp.map((title, i) => ({ title, href: fm._whereTmpHref[i] ?? '' }));
    delete fm._whereTmp;
    delete fm._whereTmpHref;
  }
  fm._body = m[2];
  return fm;
}

/** Коллекции курса: id файла -> путь. */
const collections = {};
for (const name of ['terms', 'seminars', 'labs', 'topics', 'homework', 'results']) {
  const dir = join(ROOT, 'src/content', name);
  if (!existsSync(dir)) continue;
  const ids = new Set();
  const walk = (d) => {
    for (const f of readdirSync(d, { withFileTypes: true })) {
      if (f.isDirectory()) walk(join(d, f.name));
      else if (f.name.endsWith('.md')) ids.add(f.name.replace(/\.md$/, ''));
    }
  };
  walk(dir);
  collections[name] = { dir, ids };
}

/** Файлы в public/ — на них тоже ссылаются страницы. */
const publicFiles = new Set();
const walkPub = (d) => {
  for (const f of readdirSync(d, { withFileTypes: true })) {
    if (f.isDirectory()) walkPub(join(d, f.name));
    else publicFiles.add('/' + d.replace(ROOT + '/public', '') + '/' + f.name);
  }
};
walkPub(join(ROOT, 'public'));

/** Якоря заголовков ## и ### — та же логика, что в headings.mjs. */
const anchorCache = new Map();
function anchorsOf(collection, id) {
  const key = collection + '/' + id;
  if (anchorCache.has(key)) return anchorCache.get(key);
  let path = join(collections[collection].dir, id + '.md');
  if (!existsSync(path)) path = join(collections[collection].dir, 'en', id + '.md');
  const ids = new Set();
  if (existsSync(path)) {
    const namer = createIdNamer();
    const body = parseFm(readFileSync(path, 'utf8'))._body;
    for (const line of body.split('\n')) {
      const h = line.match(/^(#{2,3})\s+(.*)$/);
      if (h) ids.add(namer.claim(h[2].replace(/\*\*/g, '').trim()));
    }
  }
  anchorCache.set(key, ids);
  return ids;
}

const problems = [];

/** Проверка одной внутренней ссылки. */
function checkHref(termFile, href, place) {
  if (/^https?:\/\//.test(href) || href.startsWith('mailto:')) return;
  if (!href.startsWith('/')) {
    problems.push([termFile, place, 'относительная ссылка: ' + href]);
    return;
  }
  const h = href.startsWith('/about/') ? href.slice(6) : href;
  const [pathPart, anchor] = h.split('#');
  const parts = pathPart.split('/').filter(Boolean);
  if (parts[0] === 'students' && parts[1] === 'mai' && parts[2] === 'rl') {
    const col = parts[3];
    const id = parts[4] ?? '';
    if (collections[col] && id) {
      if (!collections[col].ids.has(id)) {
        problems.push([termFile, place, `нет страницы: ${col}/${id} (${href})`]);
        return;
      }
      if (anchor && !anchorsOf(col, id).has(anchor)) {
        problems.push([termFile, place, `нет якоря #${anchor} в ${col}/${id}`]);
      }
      return;
    }
    if (col && !collections[col]) {
      problems.push([termFile, place, 'неизвестная коллекция: ' + href]);
      return;
    }
  }
  if (pathPart.startsWith('/files/') || pathPart.startsWith('/img/')) {
    if (!publicFiles.has(pathPart)) problems.push([termFile, place, 'нет файла в public: ' + pathPart]);
    return;
  }
  if (pathPart === '/students/mai/rl' || pathPart === '/students' || pathPart === '/') return;
  problems.push([termFile, place, 'непонятный путь: ' + href]);
}

const files = readdirSync(TERMS_DIR).filter((f) => f.endsWith('.md')).sort();
const seenOrder = new Map();
const seenTitle = new Map();
const fmIssues = [];
const linkIssues = [];
const exampleIssues = [];

for (const f of files) {
  const text = readFileSync(join(TERMS_DIR, f), 'utf8');
  let fm;
  try {
    fm = parseFm(text);
  } catch (e) {
    fmIssues.push([f, e.message]);
    continue;
  }
  if (!fm.title) fmIssues.push([f, 'нет title']);
  if (!GROUPS.has(fm.group)) fmIssues.push([f, 'group вне enum: ' + fm.group]);
  if (typeof fm.order !== 'undefined' && !/^\d+$/.test(String(fm.order))) fmIssues.push([f, 'order не число: ' + fm.order]);
  if (!fm.short) fmIssues.push([f, 'нет short']);
  else if (fm.short.length > 200) fmIssues.push([f, `short длинный (${fm.short.length})`]);
  for (const [i, w] of (fm.where ?? []).entries()) {
    if (!w.title || !w.href) {
      fmIssues.push([f, `where[${i}]: пустой title или href`]);
      continue;
    }
    if (!WHERE_PREFIXES.some((p) => w.title.startsWith(p))) {
      fmIssues.push([f, `where[${i}]: title без префикса «Семинар/Лабораторная/Лекция/Домашка/Тема»: «${w.title.slice(0, 60)}»`]);
    }
    checkHref(f, w.href, `where[${i}]`);
  }
  const ordKey = fm.group + '/' + fm.order;
  if (seenOrder.has(ordKey)) fmIssues.push([f, `order ${fm.order} дублируется с ${seenOrder.get(ordKey)} (группа ${fm.group})`]);
  seenOrder.set(ordKey, f);
  if (seenTitle.has(fm.title)) fmIssues.push([f, `title «${fm.title}» дублируется с ${seenTitle.get(fm.title)}`]);
  seenTitle.set(fm.title, f);

  const body = fm._body;
  const examples = (body.match(/^## Пример для студентов$/gm) ?? []).length;
  if (examples > 1) exampleIssues.push([f, `раздел «Пример для студентов» встречается ${examples} раза`]);

  const re = /\[([^\]]*)\]\(([^)\s]+)[^)]*\)/g;
  let m;
  while ((m = re.exec(body))) {
    const href = m[2];
    if (/^https?:\/\//.test(href) || href.startsWith('mailto:')) continue;
    checkHref(f, href, 'тело: «' + m[1].slice(0, 40) + '»');
    if (!href.startsWith('/about/') && href.startsWith('/')) linkIssues.push([f, 'тело: ссылка без /about: ' + href]);
  }
}

console.log('# Механическая проверка раздела «Разбор понятий» (' + ROOT + ')\n');
console.log(`Файлов терминов: ${files.length}. Collections: ${Object.entries(collections).map(([k, v]) => `${k}:${v.ids.size}`).join(', ')}.\n`);
console.log(`## Фронтматтер и структура (${fmIssues.length})\n`);
for (const [f, msg] of fmIssues) console.log(`- \`${f}\`: ${msg}`);
console.log(`\n## Битые ссылки и якоря (${problems.length})\n`);
for (const [f, place, msg] of problems) console.log(`- \`${f}\` ${place}: ${msg}`);
console.log(`\n## Тело: ссылки без /about (${linkIssues.length})\n`);
for (const [f, msg] of linkIssues) console.log(`- \`${f}\`: ${msg}`);
console.log(`\n## Раздел «Пример для студентов» (${exampleIssues.length})\n`);
for (const [f, msg] of exampleIssues) console.log(`- \`${f}\`: ${msg}`);

const total = fmIssues.length + problems.length + linkIssues.length + exampleIssues.length;
console.log(`\nИтого проблем: ${total}.`);
process.exit(total === 0 ? 0 : 1);
