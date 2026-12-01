import { json, ipHash, clean, cleanText, isEmail, tooMany, readJson } from '../../lib/api.js';

const TOPICS = ['sales', 'service', 'parts', 'custom', 'investor', 'press', 'other'];

export async function onRequestPost({ request, env }) {
  if (!env.DB) return json({ ok: false, error: 'not_configured' }, 503);
  const b = await readJson(request);
  if (!b) return json({ ok: false, error: 'bad_request' }, 400);
  if (b.website) return json({ ok: true });

  const d = {
    name: clean(b.name), email: clean(b.email).toLowerCase(), phone: clean(b.phone, 32),
    topic: TOPICS.includes(b.topic) ? b.topic : 'other', message: cleanText(b.message), lang: b.lang === 'en' ? 'en' : 'tr',
  };
  if (!d.name || !isEmail(d.email) || d.message.length < 2 || b.kvkk !== true)
    return json({ ok: false, error: 'invalid' }, 422);

  const h = await ipHash(request, env);
  if (await tooMany(env, 'messages', h, 5)) return json({ ok: false, error: 'rate_limited' }, 429);

  await env.DB.prepare('INSERT INTO messages (name,email,phone,topic,message,lang,ip_hash) VALUES (?,?,?,?,?,?,?)')
    .bind(d.name, d.email, d.phone, d.topic, d.message, d.lang, h).run();
  return json({ ok: true }, 201);
}
