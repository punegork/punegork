import { json, readJson, clean } from '../../lib/api.js';

// Sahip portalı: erişim kodu ile tek bir aracın profilini döndürür
async function find(env, k) {
  if (typeof k !== 'string' || k.length < 10 || k.length > 80) return null;
  return env.DB.prepare('SELECT * FROM owners WHERE token = ?').bind(clean(k, 80).toUpperCase()).first();
}

export async function onRequestGet({ request, env }) {
  if (!env.DB) return json({ error: 'not_configured' }, 503);
  const o = await find(env, new URL(request.url).searchParams.get('k'));
  if (!o) { await new Promise(r => setTimeout(r, 600)); return json({ error: 'not_found' }, 404); }
  const ev = await env.DB.prepare('SELECT at, kind, title, detail FROM owner_events WHERE owner_id = ? ORDER BY at DESC, id DESC').bind(o.id).all();
  let settings = {};
  try { settings = JSON.parse(o.settings || '{}'); } catch {}
  return json({
    unit_no: o.unit_no, name: o.name.split(' ')[0], config: o.config, stage: o.stage,
    settings, community_opt_in: !!o.community_opt_in, events: ev.results,
  }, 200, { 'x-robots-tag': 'noindex' });
}

export async function onRequestPost({ request, env }) {
  if (!env.DB) return json({ error: 'not_configured' }, 503);
  const b = await readJson(request);
  const o = b && await find(env, b.k);
  if (!o) { await new Promise(r => setTimeout(r, 600)); return json({ ok: false, error: 'not_found' }, 404); }
  if ('community_opt_in' in b) await env.DB.prepare('UPDATE owners SET community_opt_in = ? WHERE id = ?').bind(b.community_opt_in ? 1 : 0, o.id).run();
  return json({ ok: true });
}
