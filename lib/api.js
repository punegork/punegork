// Ortak yardımcılar (Pages Functions tarafından içe aktarılır, route değildir)
export const json = (data, status = 200, extra = {}) =>
  new Response(JSON.stringify(data), {
    status,
    headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store', ...extra },
  });

export const UNIT_STATUS = ['available', 'reserved', 'production', 'testing', 'delivered'];
export const RES_STATUS = ['new', 'contacted', 'confirmed', 'cancelled'];
export const MSG_STATUS = ['new', 'answered', 'closed'];

export async function ipHash(request, env) {
  const ip = request.headers.get('cf-connecting-ip') || '';
  const data = new TextEncoder().encode((env.IP_SALT || 'punegork') + '|' + ip);
  const buf = await crypto.subtle.digest('SHA-256', data);
  return [...new Uint8Array(buf)].map(b => b.toString(16).padStart(2, '0')).join('').slice(0, 32);
}

export const clean = (v, max = 160) => (typeof v === 'string' ? v.trim().replace(/[\u0000-\u001f\u007f]/g, ' ').slice(0, max) : '');
export const cleanText = (v, max = 2000) => (typeof v === 'string' ? v.trim().replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f\u007f]/g, '').slice(0, max) : '');
export const isEmail = v => /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v) && v.length <= 160;
export const isPhone = v => v.replace(/\D/g, '').length >= 10 && v.length <= 32;

// Aynı IP özetinden son 1 saatte gelen kayıt sayısı
export async function tooMany(env, table, hash, limit) {
  const r = await env.DB.prepare(`SELECT COUNT(*) AS n FROM ${table} WHERE ip_hash = ? AND created_at > datetime('now','-1 hour')`).bind(hash).first();
  return (r?.n || 0) >= limit;
}

export async function readJson(request) {
  const len = +(request.headers.get('content-length') || 0);
  if (len > 20000) return null;
  try { return await request.json(); } catch { return null; }
}

// Sabit zamanlı karşılaştırma
export function safeEqual(a, b) {
  if (typeof a !== 'string' || typeof b !== 'string') return false;
  const x = new TextEncoder().encode(a), y = new TextEncoder().encode(b);
  let d = x.length ^ y.length;
  for (let i = 0; i < Math.max(x.length, y.length); i++) d |= (x[i] || 0) ^ (y[i] || 0);
  return d === 0;
}

export const STAGES = ['order', 'chassis', 'assembly', 'electrical', 'testing', 'ready', 'delivered'];
export const EVENT_KINDS = ['production', 'service', 'setup', 'note'];
export const STAGE_LABEL = {order: 'Sipariş alındı', chassis: 'Şasi üretimi', assembly: 'Montaj', electrical: 'Elektrik ve batarya', testing: 'Test ve ayar', ready: 'Teslime hazır', delivered: 'Teslim edildi'};
// Üretim aşamasına karşılık gelen lansman birimi durumu
export const STAGE_UNIT = {order: 'reserved', chassis: 'production', assembly: 'production', electrical: 'production', testing: 'testing', ready: 'testing', delivered: 'delivered'};
export function newToken() {
  const b = crypto.getRandomValues(new Uint8Array(18));
  return [...b].map(x => x.toString(36).padStart(2, '0')).join('').slice(0, 24).toUpperCase().replace(/(.{6})(?=.)/g, '$1-');
}
