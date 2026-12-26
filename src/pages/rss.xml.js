import rss from '@astrojs/rss';
import { getPosts } from '../lib/posts.js';
import { SITE } from '../lib/site.js';
export function GET(context) {
  return rss({ title: SITE.name, description: SITE.description, site: context.site, items: getPosts().map((p) => ({ title: p.title, description: p.description, pubDate: p.date, link: p.url, categories: p.tags })) , customData: '<language>es</language>', trailingSlash: false });
}
