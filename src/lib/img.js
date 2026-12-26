import IMG from './images.json';
const FP = 'https://commons.wikimedia.org/wiki/Special:FilePath/';
const FILE = 'https://commons.wikimedia.org/wiki/File:';
export function getImg(key, width = 1200) {
  const i = IMG[key];
  if (!i) return null;
  const name = encodeURIComponent(i.f.replace(/ /g, '_'));
  return { src: `${FP}${name}?width=${width}`, alt: i.alt, credit: i.credit, lic: i.lic, licurl: i.licurl, page: `${FILE}${name}` };
}
