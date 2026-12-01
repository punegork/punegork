// İlk istekte D1 şemasını kurar (tüm ifadeler IF NOT EXISTS / OR IGNORE; tekrar çalışması zararsızdır).
import { SCHEMA } from '../../lib/schema.js';
let ready = null;
export async function onRequest(ctx) {
  if (ctx.env.DB) {
    ready ??= ctx.env.DB.batch(SCHEMA.map(s => ctx.env.DB.prepare(s))).catch(e => { ready = null; throw e; });
    try { await ready; } catch (e) { return new Response(JSON.stringify({ ok: false, error: 'db' }), { status: 503, headers: { 'content-type': 'application/json' } }); }
  }
  return ctx.next();
}
