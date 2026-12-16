import { readFile, writeFile } from 'node:fs/promises';

const site = 'https://cykx-ok.github.io';

async function load(name) {
  let payload;
  if (process.argv.includes('--local')) {
    payload = JSON.parse(await readFile(new URL(`../cykx-ok.github.io/content/${name}.json`, import.meta.url)));
  } else {
    const response = await fetch(`${site}/content/${name}.json`, {
      redirect: 'error',
      signal: AbortSignal.timeout(20000),
    });
    if (!response.ok) throw new Error(`${name}.json: HTTP ${response.status}`);
    payload = await response.json();
  }
  const data = payload[name === 'site' ? 'posts' : 'projects'];
  if (!Array.isArray(data) || !data.length) throw new Error(`Invalid ${name}.json`);
  return data;
}

function label(text) {
  if (typeof text !== 'string' || !text.trim()) throw new Error('Missing label');
  return text.trim().replace(/\s+/g, ' ').replace(/[\\`*_{}[\]()<>!~&|@]/g, char => `&#${char.codePointAt(0)};`);
}

function timestamp(date) {
  if (typeof date !== 'string' || !/^\d{4}-\d{2}-\d{2}(?:T[\d:.]+(?:Z|[+-]\d\d:\d\d))?$/.test(date) ||
      !Number.isFinite(Date.parse(date)) || new Date(date.slice(0, 10)).toISOString().slice(0, 10) !== date.slice(0, 10)) {
    throw new Error('Invalid date');
  }
  return Date.parse(date);
}

function articles(posts, projects) {
  const featured = new Set(projects.map(project => project.postId));
  const published = posts.filter(post => featured.has(post.id) && (post.draft === false || post.draft === undefined));
  if (!published.length) throw new Error('No published posts');
  return published.map(({ date, id, title }) => {
    if (!Number.isSafeInteger(id) || id < 1 || date.length !== 10) throw new Error('Invalid post');
    return { time: timestamp(date), line: `- \`${date}\`　[${label(title)}](${site}/posts/${id}/)` };
  }).sort((first, second) => second.time - first.time).map(post => post.line);
}

function versions(projects) {
  return projects.map(({ repo, name, releases }) => {
    if (typeof repo !== 'string' || !/^[\w-][\w.-]*$/.test(repo) || !Array.isArray(releases)) {
      throw new Error('Invalid project');
    }
    const url = `https://github.com/cykx-ok/${repo}`;
    const displayName = repo === 'interview-board-mac' ? '菜鱼面试小助手' : name;
    const project = `- [${label(displayName)}](${url})`;
    if (!releases.length) return `${project} · 暂无发布版本`;
    const [latest] = releases;
    timestamp(latest.date);
    if (typeof latest.tag !== 'string' || /\s/.test(latest.tag) || /^\.{1,2}$/.test(latest.tag)) {
      throw new Error('Invalid release tag');
    }
    const tag = encodeURIComponent(latest.tag).replaceAll('(', '%28').replaceAll(')', '%29');
    return `${project} · [${label(latest.tag)}](${url}/releases/tag/${tag})`;
  });
}

function section(text, name) {
  const start = `<!-- ${name}:start -->`;
  const end = `<!-- ${name}:end -->`;
  const from = text.indexOf(start) + start.length;
  const to = text.indexOf(end);
  const newline = text.startsWith('\r\n', from) ? '\r\n' : '\n';
  if (text.split(start).length !== 2 || text.split(end).length !== 2 || from >= to ||
      !text.startsWith(newline, from) || text[to - 1] !== '\n' ||
      !text.slice(0, from - start.length).match(/(^|\n)$/) || !/^(?:\r?\n|$)/.test(text.slice(to + end.length))) {
    throw new Error(`Expected one standalone ${name} marker pair`);
  }
  return { name, from, to, newline };
}

const file = new URL('./README.md', import.meta.url);
const original = await readFile(file, 'utf8');
const sections = ['posts', 'projects'].map(name => section(original, name))
  .sort((first, second) => second.from - first.from);
if (sections[1].to >= sections[0].from) throw new Error('Overlapping markers');

const [posts, projects] = await Promise.all([load('site'), load('projects')]);
const content = { posts: articles(posts, projects), projects: versions(projects) };
let updated = original;
for (const { name, from, to, newline } of sections) {
  updated = updated.slice(0, from) + newline + content[name].join(newline) + newline + updated.slice(to);
}
if (updated !== original) await writeFile(file, updated);
