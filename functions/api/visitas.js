// Contador de visitas público (opcional). Binding KV: COUNTER. Sin binding, responde 204 y el pie de página no muestra nada.
export async function onRequestPost({ env }) {
  if (!env.COUNTER) return new Response(null, { status: 204 });
  const total = (parseInt(await env.COUNTER.get('total')) || 0) + 1;
  await env.COUNTER.put('total', String(total));
  return Response.json({ total }, { headers: { 'Cache-Control': 'no-store' } });
}
