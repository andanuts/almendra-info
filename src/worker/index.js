// Worker de Almendra.info: sirve el sitio estático (dist/) y atiende /api/*.
// Bindings opcionales (wrangler.jsonc): EMAIL (send_email), FORMS y COUNTER (KV).
// Variables: MAIL_FROM, MAIL_TO; secreto opcional TURNSTILE_SECRET.
import { EmailMessage } from 'cloudflare:email';

const LABELS = { contacto: 'Contacto', productor: 'Productor / proveedor', colaboracion: 'Colaboración / publicidad' };
const enc = (s) => '=?UTF-8?B?' + btoa(String.fromCharCode(...new TextEncoder().encode(s))) + '?=';
const redirect = (req, path) => Response.redirect(new URL(path, req.url), 303);

async function formulario(request, env) {
  const form = await request.formData();
  if (form.get('website')) return redirect(request, '/gracias'); // trampa anti-spam
  if (env.TURNSTILE_SECRET) {
    const r = await fetch('https://challenges.cloudflare.com/turnstile/v0/siteverify', {
      method: 'POST',
      body: new URLSearchParams({ secret: env.TURNSTILE_SECRET, response: form.get('cf-turnstile-response') || '', remoteip: request.headers.get('CF-Connecting-IP') || '' }),
    });
    if (!(await r.json()).success) return new Response('Verificación anti-spam fallida. Vuelva atrás e inténtelo de nuevo.', { status: 400 });
  }
  const tipo = LABELS[form.get('tipo')] ? form.get('tipo') : 'contacto';
  const data = {};
  for (const [k, v] of form.entries()) if (!['website', 'cf-turnstile-response', 'tipo'].includes(k) && typeof v === 'string') data[k] = v.slice(0, 5000);
  if (!data.email || !data.mensaje) return new Response('Faltan datos obligatorios.', { status: 400 });
  const stamp = new Date().toISOString();
  const text = `Formulario: ${LABELS[tipo]}\nFecha: ${stamp}\n\n` + Object.entries(data).map(([k, v]) => `${k}: ${v}`).join('\n');
  if (env.FORMS) await env.FORMS.put(`${stamp}-${tipo}`, JSON.stringify({ tipo, ...data }));
  if (env.EMAIL && env.MAIL_FROM && env.MAIL_TO) {
    const subject = `[Almendra.info] ${LABELS[tipo]} - ${data.nombre || data.email}${data.empresa ? ' (' + data.empresa + ')' : ''}`;
    const raw = [`From: Almendra.info <${env.MAIL_FROM}>`, `To: ${env.MAIL_TO}`, `Reply-To: ${data.email.replace(/[\r\n<>]/g, '')}`, `Subject: ${enc(subject)}`, `Message-ID: <${crypto.randomUUID()}@almendra.info>`, `Date: ${new Date().toUTCString()}`, 'MIME-Version: 1.0', 'Content-Type: text/plain; charset=UTF-8', 'Content-Transfer-Encoding: 8bit', '', text].join('\r\n');
    await env.EMAIL.send(new EmailMessage(env.MAIL_FROM, env.MAIL_TO, raw));
  }
  return redirect(request, '/gracias');
}

async function visitas(env) {
  if (!env.COUNTER) return new Response(null, { status: 204 });
  const total = (parseInt(await env.COUNTER.get('total')) || 0) + 1;
  await env.COUNTER.put('total', String(total));
  return Response.json({ total }, { headers: { 'Cache-Control': 'no-store' } });
}

export default {
  async fetch(request, env) {
    const { pathname } = new URL(request.url);
    if (request.method === 'POST' && pathname === '/api/formulario') return formulario(request, env);
    if (request.method === 'POST' && pathname === '/api/visitas') return visitas(env);
    if (pathname.startsWith('/api/')) return new Response('Not found', { status: 404 });
    return env.ASSETS.fetch(request);
  },
};
