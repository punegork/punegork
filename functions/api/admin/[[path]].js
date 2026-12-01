import { json, readJson, safeEqual, clean, cleanText, UNIT_STATUS, RES_STATUS, MSG_STATUS, STAGES, EVENT_KINDS, STAGE_LABEL, STAGE_UNIT, newToken } from '../../../lib/api.js';

const CONFIGS = ['supermoto', 'offroad17', 'undecided'];
const isDate = v => typeof v === 'string' && /^\d{4}-\d{2}-\d{2}$/.test(v);

// Yönetim API'si. Kimlik: Authorization: Bearer <ADMIN_TOKEN>
// Ek koruma olarak /admin* ve /api/admin/* yollarını Cloudflare Access ile kapatmanız önerilir.
export async function onRequest({ request, env, params }) {
  if (!env.DB) return json({ error: 'not_configured' }, 503);
  if (!env.ADMIN_TOKEN || env.ADMIN_TOKEN.length < 24) return json({ error: 'admin_token_missing' }, 503);
  const auth = request.headers.get('authorization') || '';
  if (!safeEqual(auth.replace(/^Bearer\s+/i, ''), env.ADMIN_TOKEN)) {
    await new Promise(r => setTimeout(r, 800));
    return json({ error: 'unauthorized' }, 401);
  }
  const path = Array.isArray(params.path) ? params.path : [];
  const [res, id, sub] = path;
  const m = request.method;
  const DB = env.DB;

  if (m === 'GET' && res === 'summary') {
    const [settings, units, reservations, messages, owners, events] = await Promise.all([
      DB.prepare('SELECT key, value FROM settings').all(),
      DB.prepare('SELECT * FROM units ORDER BY no').all(),
      DB.prepare('SELECT id,ref,created_at,name,email,phone,city,contact_pref,usage,config,note,lang,status,unit_no,admin_note FROM reservations ORDER BY id DESC LIMIT 500').all(),
      DB.prepare('SELECT id,created_at,name,email,phone,topic,message,lang,status FROM messages ORDER BY id DESC LIMIT 500').all(),
      DB.prepare('SELECT * FROM owners ORDER BY unit_no').all(),
      DB.prepare('SELECT * FROM owner_events ORDER BY at DESC, id DESC').all(),
    ]);
    return json({
      settings: Object.fromEntries(settings.results.map(s => [s.key, s.value])),
      units: units.results, reservations: reservations.results, messages: messages.results,
      owners: owners.results, events: events.results,
    });
  }

  if (m === 'PUT' && res === 'settings') {
    const b = await readJson(request);
    if (!b) return json({ error: 'bad_request' }, 400);
    if ('launch_open' in b) await DB.prepare("UPDATE settings SET value = ? WHERE key = 'launch_open'").bind(b.launch_open ? '1' : '0').run();
    return json({ ok: true });
  }

  if (m === 'PATCH' && res === 'units' && id) {
    const no = +id, b = await readJson(request);
    if (!b || !(no >= 1 && no <= 99)) return json({ error: 'bad_request' }, 400);
    if (b.status && !UNIT_STATUS.includes(b.status)) return json({ error: 'bad_status' }, 422);
    const u = await DB.prepare('SELECT * FROM units WHERE no = ?').bind(no).first();
    if (!u) return json({ error: 'not_found' }, 404);
    const status = b.status || u.status;
    let resId = u.reservation_id;
    if (status === 'available' && resId) { // birim serbest bırakılırsa rezervasyon bağı kopar
      await DB.prepare('UPDATE reservations SET unit_no = NULL WHERE id = ?').bind(resId).run();
      resId = null;
    }
    await DB.prepare("UPDATE units SET status = ?, note = ?, reservation_id = ?, updated_at = datetime('now') WHERE no = ?")
      .bind(status, 'note' in b ? cleanText(b.note, 500) : u.note, resId, no).run();
    return json({ ok: true });
  }

  if (m === 'PATCH' && res === 'reservations' && id) {
    const rid = +id, b = await readJson(request);
    const r = await DB.prepare('SELECT * FROM reservations WHERE id = ?').bind(rid).first();
    if (!b || !r) return json({ error: 'not_found' }, 404);
    if (b.status && !RES_STATUS.includes(b.status)) return json({ error: 'bad_status' }, 422);
    const status = b.status || r.status;
    let unit = 'unit_no' in b ? (b.unit_no ? +b.unit_no : null) : r.unit_no;
    if (status === 'cancelled') unit = null;
    const stmts = [];
    if (unit !== r.unit_no) {
      if (unit) {
        const u = await DB.prepare('SELECT * FROM units WHERE no = ?').bind(unit).first();
        if (!u) return json({ error: 'unit_not_found' }, 404);
        if (u.reservation_id && u.reservation_id !== rid) return json({ error: 'unit_taken' }, 409);
        stmts.push(DB.prepare("UPDATE units SET reservation_id = ?, status = CASE WHEN status = 'available' THEN 'reserved' ELSE status END, updated_at = datetime('now') WHERE no = ?").bind(rid, unit));
      }
      if (r.unit_no) stmts.push(DB.prepare("UPDATE units SET reservation_id = NULL, status = CASE WHEN status = 'reserved' THEN 'available' ELSE status END, updated_at = datetime('now') WHERE no = ? AND reservation_id = ?").bind(r.unit_no, rid));
    }
    stmts.push(DB.prepare('UPDATE reservations SET status = ?, unit_no = ?, admin_note = ? WHERE id = ?')
      .bind(status, unit, 'admin_note' in b ? cleanText(b.admin_note, 1000) : r.admin_note, rid));
    await DB.batch(stmts);
    return json({ ok: true });
  }

  if (m === 'DELETE' && res === 'reservations' && id) { // KVKK silme talebi
    const rid = +id;
    await DB.batch([
      DB.prepare("UPDATE units SET reservation_id = NULL, status = CASE WHEN status = 'reserved' THEN 'available' ELSE status END WHERE reservation_id = ?").bind(rid),
      DB.prepare('DELETE FROM reservations WHERE id = ?').bind(rid),
    ]);
    return json({ ok: true });
  }

  if (m === 'PATCH' && res === 'messages' && id) {
    const b = await readJson(request);
    if (!b || !MSG_STATUS.includes(b.status)) return json({ error: 'bad_status' }, 422);
    await DB.prepare('UPDATE messages SET status = ? WHERE id = ?').bind(b.status, +id).run();
    return json({ ok: true });
  }

  if (m === 'DELETE' && res === 'messages' && id) {
    await DB.prepare('DELETE FROM messages WHERE id = ?').bind(+id).run();
    return json({ ok: true });
  }

  // ---- sahipler / dijital araç profili ----
  if (m === 'POST' && res === 'owners' && !id) {
    const b = await readJson(request);
    const no = +(b && b.unit_no), name = clean(b && b.name);
    if (!(no >= 1 && no <= 99) || !name) return json({ error: 'bad_request' }, 400);
    const u = await DB.prepare('SELECT * FROM units WHERE no = ?').bind(no).first();
    if (!u) return json({ error: 'unit_not_found' }, 404);
    if (await DB.prepare('SELECT id FROM owners WHERE unit_no = ?').bind(no).first()) return json({ error: 'owner_exists' }, 409);
    const token = newToken();
    const config = CONFIGS.includes(b.config) ? b.config : 'undecided';
    const rid = b.reservation_id ? +b.reservation_id : u.reservation_id || null;
    const r = await DB.prepare('INSERT INTO owners (unit_no, reservation_id, name, config, token) VALUES (?,?,?,?,?)').bind(no, rid, name, config, token).run();
    const oid = r.meta.last_row_id;
    await DB.batch([
      DB.prepare("INSERT INTO owner_events (owner_id, kind, title) VALUES (?, 'production', ?)").bind(oid, STAGE_LABEL.order),
      DB.prepare("UPDATE units SET status = CASE WHEN status = 'available' THEN 'reserved' ELSE status END, updated_at = datetime('now') WHERE no = ?").bind(no),
    ]);
    return json({ ok: true, id: oid, token }, 201);
  }

  if (m === 'PATCH' && res === 'owners' && id && !sub) {
    const b = await readJson(request);
    const o = await DB.prepare('SELECT * FROM owners WHERE id = ?').bind(+id).first();
    if (!b || !o) return json({ error: 'not_found' }, 404);
    if (b.stage && !STAGES.includes(b.stage)) return json({ error: 'bad_stage' }, 422);
    let settings = o.settings;
    if (b.settings && typeof b.settings === 'object') {
      const clean_ = {};
      Object.entries(b.settings).slice(0, 30).forEach(([k, v]) => { const kk = clean(k, 60), vv = clean(String(v), 120); if (kk && vv) clean_[kk] = vv; });
      settings = JSON.stringify(clean_);
    }
    const stage = b.stage || o.stage;
    const stmts = [DB.prepare('UPDATE owners SET name = ?, config = ?, stage = ?, settings = ? WHERE id = ?')
      .bind(b.name ? clean(b.name) : o.name, CONFIGS.includes(b.config) ? b.config : o.config, stage, settings, o.id)];
    if (stage !== o.stage) {
      stmts.push(DB.prepare("INSERT INTO owner_events (owner_id, kind, title) VALUES (?, 'production', ?)").bind(o.id, STAGE_LABEL[stage]));
      stmts.push(DB.prepare("UPDATE units SET status = ?, updated_at = datetime('now') WHERE no = ?").bind(STAGE_UNIT[stage], o.unit_no));
    }
    await DB.batch(stmts);
    return json({ ok: true });
  }

  if (m === 'POST' && res === 'owners' && id && sub === 'events') {
    const b = await readJson(request);
    if (!b || !EVENT_KINDS.includes(b.kind) || !clean(b.title)) return json({ error: 'bad_request' }, 400);
    await DB.prepare('INSERT INTO owner_events (owner_id, at, kind, title, detail) VALUES (?,?,?,?,?)')
      .bind(+id, isDate(b.at) ? b.at : new Date().toISOString().slice(0, 10), b.kind, clean(b.title, 120), cleanText(b.detail, 1000)).run();
    return json({ ok: true }, 201);
  }

  if (m === 'POST' && res === 'owners' && id && sub === 'token') {
    const token = newToken();
    await DB.prepare('UPDATE owners SET token = ? WHERE id = ?').bind(token, +id).run();
    return json({ ok: true, token });
  }

  if (m === 'DELETE' && res === 'owners' && id) {
    await DB.batch([DB.prepare('DELETE FROM owner_events WHERE owner_id = ?').bind(+id), DB.prepare('DELETE FROM owners WHERE id = ?').bind(+id)]);
    return json({ ok: true });
  }

  if (m === 'DELETE' && res === 'events' && id) {
    await DB.prepare('DELETE FROM owner_events WHERE id = ?').bind(+id).run();
    return json({ ok: true });
  }

  return json({ error: 'not_found' }, 404);
}
