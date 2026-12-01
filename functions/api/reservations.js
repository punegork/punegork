import { json, ipHash, clean, cleanText, isEmail, isPhone, tooMany, readJson } from '../../lib/api.js';

const PREF = ['phone', 'email', 'whatsapp'];
const USAGE = ['offroad', 'track', 'private', 'other'];
const CONFIG = ['supermoto', 'offroad17', 'undecided'];

export async function onRequestPost({ request, env }) {
  if (!env.DB) return json({ ok: false, error: 'not_configured' }, 503);
  const b = await readJson(request);
  if (!b) return json({ ok: false, error: 'bad_request' }, 400);
  if (b.website) return json({ ok: true, ref: 'PG-0000' }); // bal kabı: botlara sessizce başarı döner, kayıt yok

  const d = {
    name: clean(b.name), email: clean(b.email).toLowerCase(), phone: clean(b.phone, 32), city: clean(b.city, 80),
    contact_pref: PREF.includes(b.contact_pref) ? b.contact_pref : 'phone',
    usage: USAGE.includes(b.usage) ? b.usage : 'other',
    config: CONFIG.includes(b.config) ? b.config : 'undecided',
    note: cleanText(b.note), lang: b.lang === 'en' ? 'en' : 'tr',
  };
  if (!d.name || !isEmail(d.email) || !isPhone(d.phone) || !d.city || b.kvkk !== true)
    return json({ ok: false, error: 'invalid' }, 422);

  const open = await env.DB.prepare("SELECT value FROM settings WHERE key = 'launch_open'").first();
  if (open?.value !== '1') return json({ ok: false, error: 'closed' }, 409);

  const h = await ipHash(request, env);
  if (await tooMany(env, 'reservations', h, 3)) return json({ ok: false, error: 'rate_limited' }, 429);

  const r = await env.DB.prepare(
    `INSERT INTO reservations (name,email,phone,city,contact_pref,usage,config,note,lang,ip_hash) VALUES (?,?,?,?,?,?,?,?,?,?)`
  ).bind(d.name, d.email, d.phone, d.city, d.contact_pref, d.usage, d.config, d.note, d.lang, h).run();
  const id = r.meta.last_row_id;
  const ref = `PG-${new Date().getUTCFullYear()}-${String(id).padStart(4, '0')}`;
  await env.DB.prepare('UPDATE reservations SET ref = ? WHERE id = ?').bind(ref, id).run();
  return json({ ok: true, ref }, 201);
}
