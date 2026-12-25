// Pages Function: recibe los formularios (contacto, productor, colaboracion).
// Bindings esperados (Cloudflare > Pages > Settings): EMAIL (send_email), FORMS (KV, copia de seguridad).
// Variables: MAIL_FROM (ej. web@almendra.info), MAIL_TO (dirección verificada), TURNSTILE_SECRET (opcional).
import { EmailMessage } from 'cloudflare:email';
const LABELS = { contacto: 'Contacto', productor: 'Productor / proveedor', colaboracion: 'Colaboración / publicidad' };
const enc = (s) => '=?UTF-8?B?' + btoa(unescape(encodeURIComponent(s))) + '?=';
export async function onRequestPost({ request, env }) {
  const form = await request.formData();
  if (form.get('website')) return Response.redirect(new URL('/gracias', request.url), 303); // trampa anti-spam
  if (env.TURNSTILE_SECRET) {
    const r = await fetch('https://challenges.cloudflare.com/turnstile/v0/siteverify', { method: 'POST', body: new URLSearchParams({ secret: env.TURNSTILE_SECRET, response: form.get('cf-turnstile-response') || '', remoteip: request.headers.get('CF-Connecting-IP') || '' }) });
    const v = await r.json();
    if (!v.success) return new Response('Verificación anti-spam fallida. Vuelva atrás e inténtelo de nuevo.', { status: 400 });
  }
  const tipo = LABELS[form.get('tipo')] ? form.get('tipo') : 'contacto';
  const data = {};
  for (const [k, v] of form.entries()) if (!['website', 'cf-turnstile-response', 'tipo'].includes(k) && typeof v === 'string') data[k] = v.slice(0, 5000);
  if (!data.email || !data.mensaje) return new Response('Faltan datos obligatorios.', { status: 400 });
  const stamp = new Date().toISOString();
  const text = `Formulario: ${LABELS[tipo]}\nFecha: ${stamp}\n\n` + Object.entries(data).map(([k, v]) => `${k}: ${v}`).join('\n');
  if (env.FORMS) await env.FORMS.put(`${stamp}-${tipo}`, JSON.stringify({ tipo, ...data }));
  if (env.EMAIL && env.MAIL_FROM && env.MAIL_TO) {
    const subject = `[Almendra.info] ${LABELS[tipo]} — ${data.nombre || data.email}${data.empresa ? ' (' + data.empresa + ')' : ''}`;
    const raw = [`From: Almendra.info <${env.MAIL_FROM}>`, `To: ${env.MAIL_TO}`, `Reply-To: ${data.email.replace(/[\r\n<>]/g, '')}`, `Subject: ${enc(subject)}`, `Message-ID: <${crypto.randomUUID()}@almendra.info>`, `Date: ${new Date().toUTCString()}`, 'MIME-Version: 1.0', 'Content-Type: text/plain; charset=UTF-8', 'Content-Transfer-Encoding: 8bit', '', text].join('\r\n');
    await env.EMAIL.send(new EmailMessage(env.MAIL_FROM, env.MAIL_TO, raw));
  }
  return Response.redirect(new URL('/gracias', request.url), 303);
}
