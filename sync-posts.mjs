import { readFile, writeFile } from 'node:fs/promises';

const site = 'https://cykx-ok.github.io/';
const response = await fetch(`${site}content/site.json`, { signal: AbortSignal.timeout(30000) });
if (!response.ok) throw new Error(`Blog returned ${response.status}`);
const { posts } = await response.json();
if (!Array.isArray(posts)) throw new Error('Missing blog posts');

const published = posts.filter(post => post.draft === false);
if (posts.length && !published.length && !posts.every(post => post.draft === true)) {
  throw new Error('Unknown publication status');
}
const entries = published.sort((first, second) => second.date.localeCompare(first.date))
  .slice(0, 5).map(post => {
    const title = post.title.replace(/\s+/g, ' ').trim();
    if (!title || !/^\d{4}-\d{2}-\d{2}$/.test(post.date)) throw new Error('Invalid article');
    const label = title.replace(/[\\`*_{}[\]()<>!~&|]/g, char => `&#${char.codePointAt(0)};`);
    const fragment = encodeURIComponent(title).replace(/[-()]/g, char => `%${char.charCodeAt(0).toString(16)}`);
    return `- \`${post.date}\`　[${label}](${site}#:~:text=${fragment})`;
  });

const file = new URL('./README.md', import.meta.url);
const original = await readFile(file, 'utf8');
const section = /<!-- posts:start -->[\s\S]*?<!-- posts:end -->/g;
if (original.match(section)?.length !== 1) throw new Error('Missing or duplicate article section');
const updated = original.replace(section, () => ['<!-- posts:start -->', ...entries, '<!-- posts:end -->'].join('\n'));
if (updated !== original) await writeFile(file, updated);
console.log(`${entries.length} articles; ${updated === original ? 'unchanged' : 'updated'}`);
