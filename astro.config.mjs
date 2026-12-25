import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';
import fs from 'node:fs';
// Fechas de los artículos para <lastmod> del sitemap
const dates = {};
for (const f of fs.readdirSync('content/posts')) {
  const raw = fs.readFileSync(`content/posts/${f}`, 'utf8');
  const p = raw.match(/permalink: \/(\S+?)(\.html)?\n/); const d = raw.match(/(?:updated|pubDate): (\S+)/g);
  if (p && d) dates[`https://www.almendra.info/${p[1]}`] = d.pop().split(': ')[1];
}
export default defineConfig({
  site: 'https://www.almendra.info',
  trailingSlash: 'never',
  build: { format: 'file' },
  integrations: [sitemap({
    filter: (p) => !p.includes('/gracias') && !p.includes('/404'),
    serialize: (item) => { const u = item.url.replace(/\/$/, '') || item.url; if (dates[u]) item.lastmod = new Date(dates[u]).toISOString(); return item; },
  })],
});
