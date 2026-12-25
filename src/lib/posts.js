import fs from 'node:fs';
import path from 'node:path';
import { load as yamlLoad } from 'js-yaml';
const DIR = path.resolve('content/posts');
let cache;
export function getPosts() {
  if (cache) return cache;
  cache = fs.readdirSync(DIR).filter((f) => f.endsWith('.md')).map((f) => {
    const raw = fs.readFileSync(path.join(DIR, f), 'utf8');
    const m = raw.match(/^---\n([\s\S]*?)\n---\n([\s\S]*)$/);
    const data = yamlLoad(m[1]);
    let body = m[2]
      .replace(/https:\/\/www\.google\.com\/url\?q=([^&"]+)[^"]*/g, (_, u) => decodeURIComponent(u))
      .replace(/https:\/\/www\.almendra\.info\/(\d{4}\/\d{2}\/[^"#]+?)\.html/g, '/$1');
    const words = body.replace(/<[^>]+>/g, ' ').split(/\s+/).filter(Boolean).length;
    const route = String(data.permalink).replace(/^\//, '').replace(/\.html$/, '');
    return { ...data, body, words, route, url: '/' + route, date: new Date(data.pubDate) };
  }).sort((a, b) => b.date - a.date);
  return cache;
}
export const fmtDate = (d) => d.toLocaleDateString('es-ES', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'Europe/Madrid' });
