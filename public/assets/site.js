(() => {
  const d = document, root = d.documentElement, EN = root.lang === 'en';
  root.classList.add('js');
  const T = EN ? {
    st: {available:'Available', reserved:'Reserved', production:'In production', testing:'Final inspection', delivered:'Delivered'},
    remaining: n => n === 0 ? 'All launch units are reserved.' : `${n} of 9 launch units available.`,
    offline: 'Live availability could not be loaded. You can still apply; we confirm availability in writing.',
    closed: 'Launch reservations are currently closed. You can still leave a message.',
    sending: 'Sending…', required: 'This field is required.', email: 'Enter a valid email address.', phone: 'Enter a valid phone number.',
    resOk: r => `<h3>Application received</h3><p>Your reference: <b>${r}</b>. Our team will contact you to finalise the details. Nothing is binding until a written agreement is signed.</p>`,
    msgOk: '<h3>Message received</h3><p>Our team will reply shortly.</p>',
    fail: '<h3>Could not send</h3><p>The form service is not reachable right now. Please write to <a href="mailto:info@punegork.com">info@punegork.com</a>.</p>',
    rate: '<h3>Too many attempts</h3><p>Please try again later or email <a href="mailto:info@punegork.com">info@punegork.com</a>.</p>',
    menu: 'Menu', close: 'Close'
  } : {
    st: {available:'Müsait', reserved:'Rezerve', production:'Üretimde', testing:'Son kontrolde', delivered:'Teslim edildi'},
    remaining: n => n === 0 ? 'Lansman serisinin tamamı rezerve edildi.' : `9 adetlik lansman serisinde ${n} adet müsait.`,
    offline: 'Güncel müsaitlik bilgisi şu an alınamadı. Yine de başvurabilirsiniz; müsaitliği yazılı olarak teyit ederiz.',
    closed: 'Lansman rezervasyonları şu an kapalı. Bize mesaj bırakabilirsiniz.',
    sending: 'Gönderiliyor…', required: 'Bu alan zorunludur.', email: 'Geçerli bir e-posta adresi girin.', phone: 'Geçerli bir telefon numarası girin.',
    resOk: r => `<h3>Başvurunuz alındı</h3><p>Başvuru numaranız: <b>${r}</b>. Ekibimiz ayrıntıları belirlemek için sizinle iletişime geçecek. Yazılı sözleşme imzalanana kadar hiçbir taraf için bağlayıcı değildir.</p>`,
    msgOk: '<h3>Mesajınız alındı</h3><p>Ekibimiz en kısa sürede yanıt verecek.</p>',
    fail: '<h3>Gönderilemedi</h3><p>Form hizmetine şu an ulaşılamıyor. Lütfen <a href="mailto:info@punegork.com">info@punegork.com</a> adresine yazın.</p>',
    rate: '<h3>Çok fazla deneme</h3><p>Lütfen daha sonra tekrar deneyin ya da <a href="mailto:info@punegork.com">info@punegork.com</a> adresine yazın.</p>',
    menu: 'Menü', close: 'Kapat'
  };
  const esc = s => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

  // header
  const hdr = d.querySelector('.hdr'), mb = d.querySelector('.menu-btn');
  const solid = () => hdr && hdr.classList.toggle('solid', scrollY > 30 || !d.querySelector('.hero'));
  addEventListener('scroll', solid, {passive: true}); solid();
  if (mb) mb.addEventListener('click', () => {
    const o = hdr.classList.toggle('open');
    mb.setAttribute('aria-expanded', o); mb.textContent = o ? T.close : T.menu;
  });
  d.addEventListener('keydown', e => { if (e.key === 'Escape' && hdr && hdr.classList.contains('open')) mb.click(); });

  // reveal


  // launch status (gerçek API; yoksa dürüst çevrimdışı mesajı)
  const grids = d.querySelectorAll('[data-units]'), lines = d.querySelectorAll('[data-launch-line]');
  if (grids.length || lines.length || d.querySelector('form[data-form=reservation]')) {
    const ctl = new AbortController(); setTimeout(() => ctl.abort(), 6000);
    fetch(new URL('/api/launch', location.origin), {signal: ctl.signal, headers: {accept: 'application/json'}})
      .then(r => { if (!r.ok) throw 0; return r.json(); })
      .then(j => {
        if (!j || !Array.isArray(j.units)) throw 0;
        grids.forEach(g => g.hidden = false);
        grids.forEach(g => g.querySelectorAll('.unit').forEach(u => {
          const x = j.units.find(v => v.no === +u.dataset.no);
          if (!x) return;
          u.dataset.s = x.status;
          u.querySelector('span').textContent = T.st[x.status] || '';
        }));
        const free = j.units.filter(u => u.status === 'available').length;
        lines.forEach(l => l.textContent = j.open ? T.remaining(free) : T.closed);
        if (!j.open) d.querySelectorAll('form[data-form=reservation] [type=submit]').forEach(b => b.disabled = true);
      })
      .catch(() => lines.forEach(l => l.textContent = T.offline));
  }

  // forms
  d.querySelectorAll('form[data-form]').forEach(f => {
    const kind = f.dataset.form, box = f.querySelector('.msg'), btn = f.querySelector('[type=submit]'), label = btn.textContent;
    const show = (html, ok) => { box.innerHTML = html; box.className = 'msg on ' + (ok ? 'ok' : 'bad'); box.focus(); };
    f.addEventListener('submit', async e => {
      e.preventDefault();
      let bad = null;
      f.querySelectorAll('[required]').forEach(el => {
        const er = d.getElementById(el.id + '-err');
        let m = '';
        if (el.type === 'checkbox' ? !el.checked : !el.value.trim()) m = T.required;
        else if (el.type === 'email' && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(el.value.trim())) m = T.email;
        else if (el.type === 'tel' && el.value.replace(/\D/g, '').length < 10) m = T.phone;
        el.setAttribute('aria-invalid', m ? 'true' : 'false');
        if (er) er.textContent = m;
        if (m && !bad) bad = el;
      });
      if (bad) { bad.focus(); return; }
      const data = Object.fromEntries(new FormData(f));
      f.querySelectorAll('input[type=checkbox]').forEach(c => data[c.name] = c.checked);
      data.lang = EN ? 'en' : 'tr';
      btn.disabled = true; btn.textContent = T.sending;
      try {
        const r = await fetch(new URL(kind === 'reservation' ? '/api/reservations' : '/api/contact', location.origin), {
          method: 'POST', headers: {'content-type': 'application/json', accept: 'application/json'}, body: JSON.stringify(data)
        });
        const j = await r.json().catch(() => null);
        if (r.status === 429) show(T.rate, false);
        else if (r.ok && j && j.ok) { show(kind === 'reservation' ? T.resOk(esc(j.ref)) : T.msgOk, true); f.reset(); }
        else show(T.fail, false);
      } catch { show(T.fail, false); }
      btn.disabled = false; btn.textContent = label;
    });
  });

  // gallery lightbox
  const lb = d.querySelector('dialog.lb');
  if (lb) {
    const items = [...d.querySelectorAll('.gal button')];
    const img = lb.querySelector('img'), cap = lb.querySelector('.lb-bar p');
    let i = 0;
    const open = n => { i = (n + items.length) % items.length; const b = items[i]; img.src = b.dataset.src; img.alt = b.dataset.alt; cap.textContent = b.dataset.cap; if (!lb.open) lb.showModal(); };
    items.forEach((b, n) => b.addEventListener('click', () => open(n)));
    lb.querySelector('[data-prev]').addEventListener('click', () => open(i - 1));
    lb.querySelector('[data-next]').addEventListener('click', () => open(i + 1));
    lb.querySelector('[data-close]').addEventListener('click', () => lb.close());
    lb.addEventListener('click', e => { if (e.target === lb) lb.close(); });
    lb.addEventListener('keydown', e => { if (e.key === 'ArrowLeft') open(i - 1); if (e.key === 'ArrowRight') open(i + 1); });
  }

  // konfigürasyon seçici
  d.querySelectorAll('.cfg').forEach(c => {
    const tabs = [...c.querySelectorAll('[role=tab]')];
    const set = k => { c.dataset.cfg = k; tabs.forEach(t => { const on = t.dataset.c === k; t.setAttribute('aria-selected', on); t.tabIndex = on ? 0 : -1; }); };
    tabs.forEach((t, i) => {
      t.addEventListener('click', () => set(t.dataset.c));
      t.addEventListener('keydown', e => { if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') { const n = tabs[(i + (e.key === 'ArrowRight' ? 1 : -1) + tabs.length) % tabs.length]; set(n.dataset.c); n.focus(); } });
    });
    set(c.dataset.cfg);
  });

  // renk seçenekleri
  d.querySelectorAll('[data-colors]').forEach(sec => {
    let D; try { D = JSON.parse(sec.dataset.colors); } catch (e) { return; }
    const sws = [...sec.querySelectorAll('.sw')], vbs = [...sec.querySelectorAll('[data-v][role=tab]')];
    const imgs = [...sec.querySelectorAll('.col-img')], nm = sec.querySelector('.col-name');
    let c = (sws.find(s => s.getAttribute('aria-checked') === 'true') || sws[0]).dataset.c, v = sec.dataset.v, cur = 0, tok = 0;
    const rgb = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)).join(',');
    const glow = () => { const s = sws.find(x => x.dataset.c === c); sec.style.setProperty('--glow', rgb(s.style.getPropertyValue('--c').trim())); };
    const show = () => {
      const [src, set] = D[v][c], n = imgs[1 - cur], o = imgs[cur], my = ++tok;
      const name = sws.find(s => s.dataset.c === c).dataset.n;
      n.removeAttribute('loading'); n.srcset = set; n.src = src; n.alt = 'Raven ' + name; o.alt = '';
      const swap = () => { if (my !== tok) return; n.classList.add('on'); n.removeAttribute('aria-hidden'); o.classList.remove('on'); o.setAttribute('aria-hidden', 'true'); cur = 1 - cur; };
      (n.decode ? n.decode() : Promise.resolve()).then(swap, swap);
      nm.textContent = name; sec.dataset.v = v; glow();
    };
    const pick = (s, focus) => { sws.forEach(x => { const on = x === s; x.setAttribute('aria-checked', on); x.tabIndex = on ? 0 : -1; }); if (focus) s.focus(); if (s.dataset.c !== c) { c = s.dataset.c; show(); } };
    sws.forEach((s, i) => {
      s.addEventListener('click', () => pick(s));
      s.addEventListener('keydown', e => { const k = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key]; if (k) { e.preventDefault(); pick(sws[(i + k + sws.length) % sws.length], true); } });
      s.addEventListener('pointerenter', () => { const p = new Image(); p.srcset = D[v][s.dataset.c][1]; p.sizes = imgs[0].sizes; }, { once: true });
    });
    vbs.forEach(b => b.addEventListener('click', () => { vbs.forEach(x => x.setAttribute('aria-selected', x === b)); if (b.dataset.v !== v) { v = b.dataset.v; show(); } }));
    glow();
  });

  // sahip portalı (gerçek API; erişim kodu yalnızca bu sekmede tutulur)
  const op = d.querySelector('[data-owner]');
  if (op) {
    const P = EN ? {
      stages: {order:'Order', chassis:'Chassis', assembly:'Assembly', electrical:'Electrical', testing:'Final inspection', ready:'Ready', delivered:'Delivered'},
      cfg: {supermoto:'Supermoto 16″', offroad17:'Off-Road 17″', undecided:'To be selected'},
      kind: {production:'Build', service:'Service', setup:'Setup', note:'Note'},
      build:'Build progress', settings:'Vehicle details', none:'', history:'History', empty:'No entries yet.',
      community:'Tell me about owner ride days and meet-ups', saved:'Preference saved.', owner:'Owner', bad:'<h3>Code not recognised</h3><p>Check the code and try again.</p>',
      off:'<h3>Profile service unavailable</h3><p>Please try again later or write to <a href="mailto:info@punegork.com">info@punegork.com</a>.</p>', logout:'Close profile'
    } : {
      stages: {order:'Sipariş', chassis:'Şasi', assembly:'Montaj', electrical:'Elektrik', testing:'Son kontrol', ready:'Hazır', delivered:'Teslim'},
      cfg: {supermoto:'Supermoto 16″', offroad17:'Off-Road 17″', undecided:'Seçilecek'},
      kind: {production:'Üretim', service:'Servis', setup:'Ayar', note:'Not'},
      build:'Üretim durumu', settings:'Araç bilgileri', none:'', history:'Geçmiş', empty:'Henüz kayıt yok.',
      community:'Sahip sürüş günleri ve buluşmalarından haberdar olmak istiyorum', saved:'Tercihiniz kaydedildi.', owner:'Sahip', bad:'<h3>Kod tanınmadı</h3><p>Kodu kontrol edip tekrar deneyin.</p>',
      off:'<h3>Profil hizmetine ulaşılamıyor</h3><p>Lütfen daha sonra tekrar deneyin ya da <a href="mailto:info@punegork.com">info@punegork.com</a> adresine yazın.</p>', logout:'Profili kapat'
    };
    const ORDER = ['order','chassis','assembly','electrical','testing','ready','delivered'];
    const form = op.querySelector('#of'), box = form.querySelector('.msg'), prof = op.querySelector('#profile');
    let code = '';
    const url = new URL(location.href);
    if (url.searchParams.get('k')) { code = url.searchParams.get('k'); url.searchParams.delete('k'); history.replaceState(null, '', url.pathname + url.hash); }
    else { try { code = sessionStorage.getItem('pg_owner') || ''; } catch {} }
    const api = (method, body) => fetch(new URL('/api/owner' + (method === 'GET' ? '?k=' + encodeURIComponent(code) : ''), location.origin),
      {method, headers: {accept: 'application/json', 'content-type': 'application/json'}, body: body ? JSON.stringify({k: code, ...body}) : undefined});
    const render = o => {
      const si = ORDER.indexOf(o.stage);
      const st = ORDER.map((k, i) => `<div class="${i < si ? 'done' : i === si ? 'now' : ''}">${P.stages[k]}</div>`).join('');
      const sets = Object.entries(o.settings || {});
      const ev = (o.events || []).map(e => `<li><time>${esc(e.at)}</time><div><b>${esc(P.kind[e.kind] || e.kind)} · ${esc(e.title)}</b>${e.detail ? `<p>${esc(e.detail)}</p>` : ''}</div></li>`).join('');
      prof.innerHTML = `<div class="op-head"><div><p class="label">${esc(P.cfg[o.config] || '')}</p><div class="serial">Raven</div></div>
        <div><span class="mute">${P.owner}</span><h3 style="margin:4px 0 0">${esc(o.name)}</h3></div></div>
        <h3>${P.build}</h3><div class="stages">${st}</div>
        <div class="split"><div>${sets.length ? `<h3>${P.settings}</h3><table class="spec"><tbody>${sets.map(([k, v]) => `<tr><th scope="row">${esc(k)}</th><td>${esc(v)}</td></tr>`).join('')}</tbody></table>` : ''}
        <label class="chk" for="opt" style="margin-top:30px"><input type="checkbox" id="opt"${o.community_opt_in ? ' checked' : ''}><span>${P.community}</span></label><p class="mute" id="optmsg" aria-live="polite" style="font-size:14px"></p></div>
        <div><h3>${P.history}</h3>${ev ? `<ol class="tl">${ev}</ol>` : `<p class="mute">${P.empty}</p>`}</div></div>
        <p style="margin-top:40px"><button class="btn line" type="button" id="oplogout">${P.logout}</button></p>`;
      form.hidden = true; prof.hidden = false;
      prof.querySelector('#opt').addEventListener('change', async e => {
        const r = await api('POST', {community_opt_in: e.target.checked}).catch(() => null);
        prof.querySelector('#optmsg').textContent = r && r.ok ? P.saved : '';
        if (!r || !r.ok) e.target.checked = !e.target.checked;
      });
      prof.querySelector('#oplogout').addEventListener('click', () => { try { sessionStorage.removeItem('pg_owner'); } catch {} code = ''; prof.hidden = true; prof.innerHTML = ''; form.hidden = false; form.reset(); });
    };
    const open = async () => {
      if (!code) return;
      try {
        const r = await api('GET'); const j = await r.json().catch(() => null);
        if (r.ok && j && j.unit_no) { try { sessionStorage.setItem('pg_owner', code); } catch {} render(j); box.className = 'msg'; }
        else { box.innerHTML = r.status === 404 || r.status === 400 ? P.bad : P.off; box.className = 'msg on bad'; }
      } catch { box.innerHTML = P.off; box.className = 'msg on bad'; }
    };
    form.addEventListener('submit', e => { e.preventDefault(); code = form.code.value.trim(); open(); });
    open();
  }

  // kaydırmalı anlatım
  const sts = d.querySelectorAll('.st-step'), sim = d.querySelectorAll('.st-frame img');
  if (sts.length && 'IntersectionObserver' in window) {
    const so = new IntersectionObserver(es => es.forEach(e => {
      if (!e.isIntersecting) return;
      const i = e.target.dataset.i;
      sts.forEach(x => x.classList.toggle('on', x === e.target));
      sim.forEach(m => m.classList.toggle('on', m.dataset.i === i));
    }), {rootMargin: '-45% 0px -45% 0px'});
    sts.forEach(x => so.observe(x));
  } else sts.forEach(x => x.classList.add('on'));
  d.querySelectorAll('[data-year]').forEach(y => y.textContent = new Date().getFullYear());
})();

/* hero sahnesi: supermoto asfaltta wheelie yapıp çıkar, off-road toprakta stoppie ile durur */
(function () {
  const bk = document.querySelector('.hero-bike .bk');
  if (!bk || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const q = s => bk.querySelector(s);
  const road = q('.road'), dirt = q('.dirt');
  const R = {
    sm: { el: q('.rider.sm'), bike: q('.sm .bike'), wr: q('.sm .wh.rear'), wf: q('.sm .wh.front'), r: 235 / 1608, ar: 0, af: 0, wr0: 0, wf0: 0, px: 0 },
    or: { el: q('.rider.or'), bike: q('.or .bike'), wr: q('.or .wh.rear'), wf: q('.or .wh.front'), r: 245.5 / 1608, ar: 0, af: 0, wr0: 0, wf0: 0, px: 0 }
  };
  /* süspansiyon: gövde görseli CSS clip-path ile yaylı kütle / salıncak / maşa alt borusu olarak 3 katmana ayrılır.
     Geometri 1608×967 görsel pikseli (y aşağı). Render pozu = maşa tam açık; arka salıncak render açısında. */
  const G = { Af: [1326.5, 687.5], Ar: [281.5, 687.5], P: [604, 518], u: [-0.385, -0.923], gy: 687.5,
              F: { sag: 22, max: 58 }, Rr: { sag: 16, max: 42 } };   // yerde sıkışma limitleri (px@1608)
  const SUS = { w: 2 * Math.PI * 2.1, z: 0.26 };                       // doğal frekans [rad/s], sönüm oranı
  for (const k of ['sm', 'or']) {
    const o = R[k];
    o.sp = q('.' + k + ' .body:not(.sa):not(.fl)'); o.sa = q('.' + k + ' .sa'); o.fl = q('.' + k + ' .fl');
    Object.assign(o, { zf: G.F.sag, vf: 0, zr: G.Rr.sag, vr: 0, v: 0, ax: 0, fUp: false, rUp: false, a0: 0, dfx: 0 });
  }
  const PXM = 836;                                                     // ≈px@1608 / m (aks arası ~1.25 m)
  /* yol profili (px@1608, x: zemin konumu px@1608). v0≈1450 px/s'de 0.009 → ~2 Hz: süspansiyon rezonansına yakın, gözle görülür */
  const bump = x => Math.sin(x * 0.0091) * 0.5 + Math.sin(x * 0.0157 + 1.3) * 0.32 + Math.sin(x * 0.031 + 0.4) * 0.18;
  function suspension(k, st, dt, groundX, dirt) {
    const o = R[k], sc = W / 1608;
    // boylamsal ivme (g) → yük transferi; dalgalanmaya karşı alçak geçiren
    const axg = Math.max(-1.3, Math.min(1.3, o.ax / (sc * PXM * 9.81)));
    const da = dt > 0 ? (st.a - o.a0) / dt : 0; o.a0 = st.a;             // pitch hızı [deg/s]
    const daP = o.da || 0; o.da = daP + (da - daP) * Math.min(1, dt * 10);
    const dda = dt > 0 ? (o.da - daP) / dt : 0;                          // pitch ivmesi [deg/s²]
    o.dda = (o.dda || 0) + (dda - (o.dda || 0)) * Math.min(1, dt * 8);
    const fUp = st.a < -1.5, rUp = st.a > 1.5;
    // geçiş darbeleri: kalkışta arka çöker, inişte ön/arka yere çarpar (sıkışma hızına impuls)
    if (!o.fUp && fUp) o.vr += 240;
    if (o.fUp && !fUp) o.vf += 520;
    if (!o.rUp && rUp) { o.vf += 260; o.vr += 300; }                // stoppie başı: arka önce basılır, sonra kalkarken açılır
    if (o.rUp && !rUp) o.vr += 420;
    o.fUp = fUp; o.rUp = rUp;
    let tf = G.F.sag - 22 * axg, tr = G.Rr.sag + 18 * axg;
    if (fUp) { tf = 0; tr = G.Rr.sag + 6 + 10 * Math.max(axg, 0); }    // wheelie: ön boşta tam açık, arka tüm yükte
    if (rUp) { tr = 0; tf = G.F.max - 4; }
    // açı değişimi: yükselirken pitch ivmesi arkayı basar, dönüş yavaşlarken salıncak geri açılır (wheelie başı + denge salınımı)
    if (!rUp && st.a < 0) tr -= 0.32 * Math.max(-70, Math.min(70, o.dda));                              // stoppie: arka boşta, ön dipte
    {                                                                    // yol girdisi: asfaltta hafif dalga, toprakta belirgin pürüz
      const xf = groundX / sc + G.Af[0], xr = groundX / sc + G.Ar[0], n = 4 + 14 * dirt;
      if (!fUp) tf += n * bump(xf); if (!rUp) tr += n * bump(xr + 400);
    }
    const n = Math.max(1, Math.ceil(dt * 240)), h = dt / n, w2 = SUS.w * SUS.w, c = 2 * SUS.z * SUS.w;
    for (let i = 0; i < n; i++) {
      o.vf += (w2 * (tf - o.zf) - c * o.vf) * h; o.zf += o.vf * h;
      o.vr += (w2 * (tr - o.zr) - c * o.vr) * h; o.zr += o.vr * h;
      if (o.zf < 0) { o.zf = 0; o.vf = Math.max(o.vf, 0); } else if (o.zf > G.F.max) { o.zf = G.F.max; o.vf = Math.min(o.vf, 0); }
      if (o.zr < 0) { o.zr = 0; o.vr = Math.max(o.vr, 0); } else if (o.zr > G.Rr.max) { o.zr = G.Rr.max; o.vr = Math.min(o.vr, 0); }
    }
    // kinematik: maşa ekseni boyunca kayma, salıncak pivot etrafında dönme; iki teker merkezi yer çizgisinde kalır
    const a = [G.Af[0] + o.zf * G.u[0], G.Af[1] + o.zf * G.u[1]];
    const vx = G.Ar[0] - G.P[0], vy = G.Ar[1] - G.P[1], phi = o.zr / Math.hypot(vx, vy);
    const cp = Math.cos(phi), sp = Math.sin(phi);
    const b = [G.P[0] + cp * vx - sp * vy, G.P[1] + sp * vx + cp * vy];   // R(phi): vx<0 olduğundan aks yukarı çıkar
    const th = Math.atan2(-(a[1] - b[1]), a[0] - b[0]), ct = Math.cos(th), st2 = Math.sin(th);
    const tx = G.Ar[0] - (ct * b[0] - st2 * b[1]), ty = G.gy - (st2 * b[0] + ct * b[1]);
    const m = (A, B, C, D, E, F) => `matrix(${A.toFixed(5)},${B.toFixed(5)},${C.toFixed(5)},${D.toFixed(5)},${(E * sc).toFixed(2)},${(F * sc).toFixed(2)})`;
    o.sp.style.transform = m(ct, st2, -st2, ct, tx, ty);
    // salıncak: S ∘ Rot_P(phi)
    const rc = cp, rs = sp, ex = G.P[0] - rc * G.P[0] + rs * G.P[1], ey = G.P[1] - rs * G.P[0] - rc * G.P[1];
    o.sa.style.transform = m(ct * rc - st2 * rs, st2 * rc + ct * rs, -(ct * rs + st2 * rc), -st2 * rs + ct * rc, ct * ex - st2 * ey + tx, st2 * ex + ct * ey + ty);
    // maşa alt borusu: S ∘ T(zf·u)
    const fx = o.zf * G.u[0], fy = o.zf * G.u[1];
    o.fl.style.transform = m(ct, st2, -st2, ct, ct * fx - st2 * fy + tx, st2 * fx + ct * fy + ty);
    o.dfx = (ct * a[0] - st2 * a[1] + tx - G.Af[0]) * sc;               // ön teker yatay kayması (aks arası kısalır)
  }
  const ss = x => x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x);
  const kf = (pts, t) => {               // [ [t, deg], ... ] smoothstep interpolation
    if (t <= pts[0][0]) return pts[0][1];
    for (let i = 1; i < pts.length; i++) if (t <= pts[i][0]) {
      const [t0, a0] = pts[i - 1], [t1, a1] = pts[i];
      return a0 + (a1 - a0) * ss((t - t0) / (t1 - t0));
    }
    return pts[pts.length - 1][1];
  };
  const WHEELIE = [[0, 0], [1.2, 0], [3.2, -42], [3.8, -39], [4.4, -44], [5.0, -40.5], [5.6, -43], [6.2, -40], [6.8, -43.5], [7.4, -41], [8.0, -43], [8.7, -41.5]];
  const STOPPIE = [[0, 0], [1.25, 0], [2.2, 21], [2.55, 22.5], [3.3, 0], [3.5, 1.2], [3.7, 0]];
  // zaman çizelgesi (s)
  const T_EXIT = 7.2, D_EXIT = 1.5, T_DIRT = 8.7, D_FADE = 0.6, T_OR = 9.4, D_BRAKE = 2.2,
        T_OR_OUT = 16.0, D_OR_OUT = 1.8, T_ASPH = 17.8, T_SM_IN = 18.4;
  let W = 0, vw = 0, left = 0, cam = 0, t = 0, last = 0, T = 17, running = true;
  const measure = () => { const b = bk.getBoundingClientRect(); W = b.width; vw = innerWidth; left = b.left; };
  measure(); addEventListener('resize', measure);
  const io = new IntersectionObserver(e => { running = e[0].isIntersecting; if (running) { last = 0; requestAnimationFrame(tick); } });
  io.observe(bk);

  function state(t) {
    const v0 = 0.9 * W, xin = -1.05 * W, E = Math.max(vw - left, W) + 0.15 * W;
    const tIn = -xin / v0; T = T_SM_IN + tIn;
    const s = { sm: { x: 0, a: 0, on: false }, or: { x: 0, a: 0, on: false }, cam: 0, dirt: 0 };
    // supermoto
    if (t < T_EXIT) { s.sm.on = true; s.cam = v0; s.sm.a = kf(WHEELIE, t); }
    else if (t < T_EXIT + D_EXIT) {
      const u = t - T_EXIT, acc = 2 * (E - v0 * D_EXIT) / (D_EXIT * D_EXIT);
      s.sm.on = true; s.sm.x = v0 * u + 0.5 * acc * u * u; s.sm.a = kf(WHEELIE, t);
    } else if (t >= T_SM_IN) { s.sm.on = true; s.sm.x = xin + v0 * (t - T_SM_IN); }
    // off-road
    if (t >= T_OR && t < T_OR_OUT + D_OR_OUT) {
      s.or.on = true; const u = t - T_OR;
      if (u < D_BRAKE) { const vi = 2 * -xin / D_BRAKE, dec = vi / D_BRAKE; s.or.x = xin + vi * u - 0.5 * dec * u * u; }
      else if (t >= T_OR_OUT) { const w = t - T_OR_OUT; s.or.x = 0.5 * (2 * E / (D_OR_OUT * D_OR_OUT)) * w * w; }
      s.or.a = kf(STOPPIE, u);
    }
    s.dirt = t < T_DIRT ? 0 : t < T_DIRT + D_FADE ? ss((t - T_DIRT) / D_FADE) : t < T_ASPH ? 1 : t < T_ASPH + D_FADE ? 1 - ss((t - T_ASPH) / D_FADE) : 0;
    return s;
  }
  function wheels(k, st, dx, dt) {
    const o = R[k], rpx = o.r * W, deg = 180 / Math.PI;
    const roll = dx / rpx * deg;                 // yerde dönen tekerin açısı
    const rearUp = st.a > 2, frontUp = st.a < -2;
    if (frontUp) o.wf0 *= Math.exp(-dt / 3.5); else o.wf0 = roll / Math.max(dt, 1e-3);
    if (rearUp) o.wr0 *= Math.exp(-dt / 1.1); else o.wr0 = roll / Math.max(dt, 1e-3);
    o.af = (o.af + o.wf0 * dt) % 360; o.ar = (o.ar + o.wr0 * dt) % 360;
    o.wf.style.transform = `translateX(${o.dfx.toFixed(2)}px) rotate(${o.af}deg)`; o.wr.style.transform = `rotate(${o.ar}deg)`;
  }
  function tick(now) {
    if (!running) return;
    const dt = last ? Math.min((now - last) / 1000, 0.05) : 0; last = now;
    t = (t + dt) % T;
    const s = state(t);
    cam += s.cam * dt;
    for (const k of ['sm', 'or']) {
      const o = R[k], st = s[k];
      o.el.style.visibility = st.on ? 'visible' : 'hidden';
      if (!st.on) { o.px = st.x; continue; }
      const dx = (st.x - o.px) + s.cam * dt; o.px = st.x;
      const v = Math.abs(dx) < W && dt > 0 ? dx / dt : o.v;
      o.ax += ((dt > 0 ? (v - o.v) / dt : 0) - o.ax) * Math.min(1, dt * 12); o.v = v;
      suspension(k, st, dt, cam + st.x, k === 'or' ? s.dirt : 0);
      o.el.style.transform = `translateX(${st.x.toFixed(1)}px)`;
      o.bike.style.transform = `rotate(${st.a.toFixed(2)}deg)`;
      wheels(k, st, Math.abs(dx) < W ? dx : 0, dt);
    }
    road.style.setProperty('--rx', (-cam % 1e5).toFixed(1) + 'px');
    road.style.setProperty('--dl', (W * 0.05).toFixed(0) + 'px');
    dirt.style.opacity = s.dirt;
    requestAnimationFrame(tick);
  }
  requestAnimationFrame(tick);
})();

/* arka süspansiyon: kareler önceden çözülüp canvas'a çizilir (src değişiminde boş kare/titreme olmaz); kesintisiz yavaş döngü; kareler arası geçiş yok (çapraz geçiş hareketli kenarlarda çift görüntü yapıyordu) */
document.querySelectorAll('.sx-stage').forEach(stage => {
  const base = stage.dataset.sx, TR = stage.dataset.tr.split(',').map(Number), N = TR.length;
  const A = stage.querySelector('.sx-a');
  const small = stage.clientWidth < 700;
  const src = i => `${base}${small ? '-s' : ''}-${String(i).padStart(2, '0')}.webp`;
  const idx = s => { if (s <= 0) return 0; if (s >= 1) return N - 1; let i = 0; while (i < N - 2 && TR[i + 1] < s) i++; return i + (s - TR[i]) / (TR[i + 1] - TR[i]); };
  const P = 7, ease = x => 0.5 - 0.5 * Math.cos(Math.PI * x);
  const prof = t => t < 3 ? ease(t / 3) : t < 3.5 ? 1 : t < 6.5 ? 1 - ease((t - 3.5) / 3) : 0;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let frames = null, cv = null, ctx = null, vis = false, raf = 0, t0 = 0, tp = 0, last = -1;
  function draw(s) {
    const i = Math.round(idx(Math.max(0, Math.min(1, s))));
    if (i === last) return; last = i;
    ctx.clearRect(0, 0, cv.width, cv.height);
    ctx.drawImage(frames[i], 0, 0, cv.width, cv.height);
  }
  function loop(now) {
    raf = 0; if (!vis) return;
    if (!t0) t0 = now - tp * 1000;
    tp = ((now - t0) / 1000) % P; draw(prof(tp));
    raf = requestAnimationFrame(loop);
  }
  const start = () => { if (frames && vis && !reduce && !raf) { t0 = 0; raf = requestAnimationFrame(loop); } };
  let loading = false;
  function load() {
    if (loading || reduce) return; loading = true;
    Promise.all(Array.from({ length: N }, (_, i) => { const im = new Image(); im.src = src(i); return im.decode().then(() => im); }))
      .then(ims => {
        frames = ims; cv = document.createElement('canvas');
        cv.width = ims[0].naturalWidth; cv.height = ims[0].naturalHeight; cv.className = 'sx-cv'; cv.setAttribute('aria-hidden', 'true');
        ctx = cv.getContext('2d'); draw(0); stage.appendChild(cv); A.style.visibility = 'hidden'; start();
      }).catch(() => {});
  }
  new IntersectionObserver(e => { vis = e[0].isIntersecting; if (vis) { load(); start(); } }, { rootMargin: '300px 0px' }).observe(stage);
});
