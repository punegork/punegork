(() => {
  const $ = s => document.querySelector(s);
  const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const U = {available:'Müsait', reserved:'Rezerve', production:'Üretimde', testing:'Testte', delivered:'Teslim edildi'};
  const R = {new:'Yeni', contacted:'Görüşüldü', confirmed:'Onaylandı', cancelled:'İptal'};
  const M = {new:'Yeni', answered:'Yanıtlandı', closed:'Kapandı'};
  const USE = {offroad:'Arazi', track:'Pist', private:'Özel mülk', other:'Diğer'};
  const CFG = {supermoto:'Supermoto 16"', offroad17:'Arazi 17"', undecided:'Kararsız'};
  const ST = {order:'Sipariş alındı', chassis:'Şasi üretimi', assembly:'Montaj', electrical:'Elektrik ve batarya', testing:'Test ve ayar', ready:'Teslime hazır', delivered:'Teslim edildi'};
  const KIND = {production:'Üretim', service:'Servis', setup:'Ayar', note:'Not'};
  const TOP = {sales:'Satış', service:'Servis', parts:'Parça', custom:'Kişiselleştirme', investor:'Yatırım', press:'Basın', other:'Diğer'};
  let tok = ''; try { tok = sessionStorage.getItem('pg_admin') || ''; } catch {}
  let data = null;

  const toast = t => { const el = $('#toast'); el.textContent = t; el.classList.add('on'); clearTimeout(toast.t); toast.t = setTimeout(() => el.classList.remove('on'), 2600); };
  const opts = (map, v) => Object.entries(map).map(([k, t]) => `<option value="${k}"${k === v ? ' selected' : ''}>${t}</option>`).join('');

  async function api(path, method = 'GET', body) {
    const r = await fetch('/api/admin/' + path, {method, headers: {authorization: 'Bearer ' + tok, 'content-type': 'application/json'}, body: body ? JSON.stringify(body) : undefined});
    const j = await r.json().catch(() => ({}));
    if (!r.ok) throw Object.assign(new Error(j.error || r.status), {status: r.status, code: j.error});
    return j;
  }

  async function load() {
    data = await api('summary');
    $('#login').hidden = true; $('#app').hidden = false; $('#logout').hidden = false;
    render();
  }

  function render() {
    const {units, reservations: rs, messages: ms, settings} = data;
    const free = units.filter(u => u.status === 'available').length;
    $('#stats').innerHTML = [
      [free, 'Müsait birim'], [units.length - free, 'Ayrılmış / üretimde'],
      [rs.filter(r => r.status === 'new').length, 'Yeni rezervasyon'], [ms.filter(m => m.status === 'new').length, 'Yeni mesaj'],
    ].map(([b, s]) => `<div><b>${b}</b><span>${s}</span></div>`).join('');
    $('#open').checked = settings.launch_open === '1';
    const byId = Object.fromEntries(rs.map(r => [r.id, r]));
    $('#units').innerHTML = units.map(u => `<tr data-no="${u.no}">
      <td><b>${String(u.no).padStart(3, '0')}</b></td>
      <td><select data-k="status">${opts(U, u.status)}</select></td>
      <td>${u.reservation_id && byId[u.reservation_id] ? esc(byId[u.reservation_id].ref + ' · ' + byId[u.reservation_id].name) : '<span class="mute">—</span>'}</td>
      <td><input data-k="note" value="${esc(u.note || '')}" maxlength="500"></td>
      <td><button class="btn" data-act="unit" type="button">Kaydet</button></td></tr>`).join('');
    const unitOpts = sel => '<option value="">—</option>' + units.map(u => `<option value="${u.no}"${u.no === sel ? ' selected' : ''}${u.reservation_id && u.no !== sel ? ' disabled' : ''}>${String(u.no).padStart(3, '0')}</option>`).join('');
    $('#res').innerHTML = rs.length ? rs.map(r => `<tr data-id="${r.id}">
      <td><b>${esc(r.ref)}</b><br><span class="mute">${esc(r.created_at)} UTC</span><br><span class="pill ${r.status === 'new' ? 'new' : ''}">${R[r.status] || esc(r.status)}</span></td>
      <td>${esc(r.name)}<br><span class="mute">${esc(r.city)} · ${r.lang === 'en' ? 'EN' : 'TR'}</span></td>
      <td><a href="mailto:${esc(r.email)}">${esc(r.email)}</a><br><a href="tel:${esc(r.phone)}">${esc(r.phone)}</a><br><span class="mute">Tercih: ${esc(r.contact_pref)}</span></td>
      <td class="wrapcell"><b>${CFG[r.config] || '—'}</b><br>${USE[r.usage] || esc(r.usage)}${r.note ? '<br><span class="mute">' + esc(r.note) + '</span>' : ''}</td>
      <td><select data-k="status">${opts(R, r.status)}</select></td>
      <td><select data-k="unit_no">${unitOpts(r.unit_no)}</select></td>
      <td><input data-k="admin_note" value="${esc(r.admin_note || '')}" maxlength="1000"></td>
      <td><div class="row"><button class="btn" data-act="res" type="button">Kaydet</button><button class="btn line" data-act="delres" type="button">Sil</button></div></td></tr>`).join('')
      : '<tr><td colspan="8" class="mute">Henüz rezervasyon yok.</td></tr>';
    const freeUnits = units.filter(u => !(data.owners || []).some(o => o.unit_no === u.no));
    $('#no-unit').innerHTML = freeUnits.map(u => `<option value="${u.no}">${String(u.no).padStart(3, '0')}${u.reservation_id && byId[u.reservation_id] ? ' · ' + esc(byId[u.reservation_id].name) : ''}</option>`).join('') || '<option value="">Boş birim yok</option>';
    const evBy = {}; (data.events || []).forEach(e => (evBy[e.owner_id] = evBy[e.owner_id] || []).push(e));
    const base = location.origin + '/sahip?k=';
    $('#owners').innerHTML = (data.owners || []).map(o => {
      let set = {}; try { set = JSON.parse(o.settings || '{}'); } catch {}
      const lines = Object.entries(set).map(([k, v]) => k + ': ' + v).join('\n');
      return `<div class="ocard" data-oid="${o.id}">
       <div class="cta" style="align-items:start"><div><h3 style="margin:0">${String(o.unit_no).padStart(3, '0')} · ${esc(o.name)}</h3><span class="mute">Topluluk: ${o.community_opt_in ? 'katılmak istiyor' : '—'}</span></div>
       <div class="row"><button class="btn line" data-act="token" type="button">Yeni kod üret</button><button class="btn line" data-act="delowner" type="button">Sil</button></div></div>
       <p class="mute" style="margin:14px 0 4px;font-size:14px">Profil bağlantısı (yalnızca sahibe):</p><div class="code">${esc(base + o.token)}</div><p class="mute" style="font-size:13px">Kod: ${esc(o.token)}</p>
       <div class="grid" style="margin-top:14px">
        <div class="fld"><label>Ad soyad</label><input data-k="name" value="${esc(o.name)}"></div>
        <div class="fld"><label>Konfigürasyon</label><select data-k="config">${opts({supermoto:'Supermoto 16″', offroad17:'Off-Road 17″', undecided:'Netleşecek'}, o.config)}</select></div>
        <div class="fld"><label>Üretim aşaması</label><select data-k="stage">${opts(ST, o.stage)}</select></div>
       </div>
       <div class="fld"><label>Araç bilgileri (her satıra “Alan: değer”, sahip profilinde görünür)</label><textarea data-k="settings" placeholder="Şasi no: RVN-004">${esc(lines)}</textarea></div>
       <button class="btn" data-act="owner" type="button">Profili kaydet</button>
       <h4 style="margin-top:26px">Geçmiş</h4>
       <div class="grid"><div class="fld"><label>Tür</label><select data-e="kind">${opts(KIND, 'service')}</select></div><div class="fld"><label>Tarih</label><input type="date" data-e="at"></div><div class="fld"><label>Başlık</label><input data-e="title" maxlength="120"></div></div>
       <div class="fld"><label>Açıklama</label><input data-e="detail" maxlength="1000"></div>
       <button class="btn line" data-act="event" type="button">Kayıt ekle</button>
       <ul class="ev">${(evBy[o.id] || []).map(e => `<li data-eid="${e.id}"><span><b>${esc(e.at)}</b> · ${KIND[e.kind] || esc(e.kind)} · ${esc(e.title)}${e.detail ? ' — ' + esc(e.detail) : ''}</span><button class="btn line" data-act="delev" type="button">Sil</button></li>`).join('') || '<li class="mute">Kayıt yok</li>'}</ul>
      </div>`;
    }).join('') || '<p class="mute">Henüz sahip yok.</p>';
    $('#msgs').innerHTML = ms.length ? ms.map(m => `<tr data-id="${m.id}">
      <td>${esc(m.created_at)} UTC</td>
      <td>${esc(m.name)}<br><a href="mailto:${esc(m.email)}">${esc(m.email)}</a>${m.phone ? '<br>' + esc(m.phone) : ''}</td>
      <td>${TOP[m.topic] || esc(m.topic)}</td>
      <td class="wrapcell">${esc(m.message)}</td>
      <td><select data-k="status">${opts(M, m.status)}</select></td>
      <td><div class="row"><button class="btn" data-act="msg" type="button">Kaydet</button><button class="btn line" data-act="delmsg" type="button">Sil</button></div></td></tr>`).join('')
      : '<tr><td colspan="6" class="mute">Henüz mesaj yok.</td></tr>';
  }

  const fail = e => toast(e.code === 'unit_taken' ? 'Bu birim başka bir rezervasyona bağlı.' : e.status === 401 ? 'Oturum geçersiz.' : 'İşlem başarısız: ' + e.message);
  const val = (tr, k) => tr.querySelector(`[data-k="${k}"]`).value;

  document.addEventListener('click', async e => {
    const b = e.target.closest('[data-act]'); if (!b) return;
    const tr = b.closest('tr') || b.closest('[data-oid]'), act = b.dataset.act;
    if (['delres', 'delmsg', 'delowner', 'token', 'delev'].includes(act) && b.dataset.armed !== '1') {
      b.dataset.t0 = b.dataset.t0 || b.textContent; b.dataset.armed = '1'; b.textContent = 'Emin misiniz?'; setTimeout(() => { b.dataset.armed = ''; b.textContent = b.dataset.t0; }, 4000); return;
    }
    b.disabled = true;
    try {
      if (act === 'unit') await api('units/' + tr.dataset.no, 'PATCH', {status: val(tr, 'status'), note: val(tr, 'note')});
      if (act === 'res') await api('reservations/' + tr.dataset.id, 'PATCH', {status: val(tr, 'status'), unit_no: val(tr, 'unit_no') || null, admin_note: val(tr, 'admin_note')});
      if (act === 'delres') await api('reservations/' + tr.dataset.id, 'DELETE');
      if (act === 'msg') await api('messages/' + tr.dataset.id, 'PATCH', {status: val(tr, 'status')});
      if (act === 'delmsg') await api('messages/' + tr.dataset.id, 'DELETE');
      if (act === 'owner') {
        const settings = {};
        tr.querySelector('[data-k=settings]').value.split('\n').forEach(l => { const i = l.indexOf(':'); if (i > 0) settings[l.slice(0, i).trim()] = l.slice(i + 1).trim(); });
        await api('owners/' + tr.dataset.oid, 'PATCH', {name: val(tr, 'name'), config: val(tr, 'config'), stage: val(tr, 'stage'), settings});
      }
      if (act === 'event') {
        const ev = k => tr.querySelector(`[data-e="${k}"]`).value;
        if (!ev('title').trim()) { toast('Başlık gerekli'); b.disabled = false; return; }
        await api('owners/' + tr.dataset.oid + '/events', 'POST', {kind: ev('kind'), at: ev('at'), title: ev('title'), detail: ev('detail')});
      }
      if (act === 'delev') await api('events/' + b.closest('[data-eid]').dataset.eid, 'DELETE');
      if (act === 'token') await api('owners/' + tr.dataset.oid + '/token', 'POST');
      if (act === 'delowner') await api('owners/' + tr.dataset.oid, 'DELETE');
      toast('Kaydedildi'); await load();
    } catch (err) { fail(err); }
    b.disabled = false;
  });

  $('#newowner').addEventListener('submit', async e => {
    e.preventDefault();
    const unit_no = $('#no-unit').value, name = $('#no-name').value.trim();
    if (!unit_no || !name) { toast('Birim ve ad gerekli'); return; }
    try { await api('owners', 'POST', {unit_no: +unit_no, name, config: $('#no-cfg').value}); $('#no-name').value = ''; toast('Sahip oluşturuldu'); await load(); }
    catch (err) { toast(err.code === 'owner_exists' ? 'Bu birimin zaten sahibi var' : 'İşlem başarısız'); }
  });
  $('#open').addEventListener('change', async e => {
    try { await api('settings', 'PUT', {launch_open: e.target.checked}); toast(e.target.checked ? 'Başvurular açıldı' : 'Başvurular kapatıldı'); }
    catch (err) { e.target.checked = !e.target.checked; fail(err); }
  });
  $('#reload').addEventListener('click', () => load().then(() => toast('Güncellendi')).catch(fail));
  $('#csv').addEventListener('click', () => {
    const cols = ['ref','created_at','name','email','phone','city','contact_pref','usage','config','note','status','unit_no','admin_note'];
    const q = v => '"' + String(v ?? '').replace(/"/g, '""') + '"';
    const csv = '﻿' + cols.join(',') + '\n' + data.reservations.map(r => cols.map(c => q(r[c])).join(',')).join('\n');
    const a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([csv], {type: 'text/csv;charset=utf-8'}));
    a.download = 'punegork-rezervasyonlar.csv'; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 2000);
  });
  $('#logout').addEventListener('click', () => { try { sessionStorage.removeItem('pg_admin'); } catch {} location.reload(); });

  $('#lf').addEventListener('submit', async e => {
    e.preventDefault();
    tok = $('#tok').value.trim();
    const m = $('#lmsg');
    try { await load(); try { sessionStorage.setItem('pg_admin', tok); } catch {} }
    catch (err) {
      m.className = 'msg on bad';
      m.innerHTML = err.status === 401 ? '<h3>Anahtar hatalı</h3>'
        : err.code === 'admin_token_missing' ? '<h3>ADMIN_TOKEN tanımlı değil</h3><p>Cloudflare Pages ayarlarından en az 24 karakterlik bir ADMIN_TOKEN gizli değişkeni ekleyin.</p>'
        : err.code === 'not_configured' ? '<h3>Veritabanı bağlı değil</h3><p>D1 veritabanını DB adıyla Pages projesine bağlayın.</p>'
        : '<h3>API\'ye ulaşılamadı</h3><p>Panel yalnızca site Cloudflare Pages Functions ile yayınlandığında çalışır.</p>';
      m.focus();
    }
  });
  if (tok) load().catch(() => { tok = ''; });
})();
