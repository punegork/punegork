import { json } from '../../lib/api.js';

// Herkese açık: lansman serisi durumu (kişisel veri içermez)
export async function onRequestGet({ env }) {
  if (!env.DB) return json({ error: 'not_configured' }, 503);
  const [units, open] = await Promise.all([
    env.DB.prepare('SELECT no, status FROM units ORDER BY no').all(),
    env.DB.prepare("SELECT value FROM settings WHERE key = 'launch_open'").first(),
  ]);
  return json({ total: units.results.length, open: open?.value === '1', units: units.results },
    200, { 'cache-control': 'public, max-age=30' });
}
