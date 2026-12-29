// Worker de Almendra.info: sirve el sitio estático (dist/), redirige almendra.info -> www y atiende /api/visitas.
// Los formularios se envían directamente a Web3Forms. Binding opcional: COUNTER (KV) para el contador de visitas.

async function visitas(env) {
  if (!env.COUNTER) return new Response(null, { status: 204 });
  const total = (parseInt(await env.COUNTER.get('total')) || 0) + 1;
  await env.COUNTER.put('total', String(total));
  return Response.json({ total }, { headers: { 'Cache-Control': 'no-store' } });
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.hostname === 'almendra.info') { url.hostname = 'www.almendra.info'; return Response.redirect(url.toString(), 301); }
    if (url.pathname.length > 1 && url.pathname.endsWith('/') && !url.pathname.startsWith('/.well-known/')) {
      url.pathname = url.pathname.replace(/\/+$/, '');
      return Response.redirect(url.toString(), 301);
    }
    if (url.pathname.endsWith('.html') && url.pathname !== '/index.html') {
      url.pathname = url.pathname.slice(0, -5);
      return Response.redirect(url.toString(), 301);
    }
    if (url.pathname === '/index.html' || url.pathname === '/index') { url.pathname = '/'; return Response.redirect(url.toString(), 301); }
    if (request.method === 'POST' && url.pathname === '/api/visitas') return visitas(env);
    if (url.pathname.startsWith('/api/')) return new Response('Not found', { status: 404 });
    return env.ASSETS.fetch(request);
  },
};
