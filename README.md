# punegork.com

Statik site (TR + EN) + Cloudflare Pages Functions + D1. Çerez, analitik ve dış kaynak yok; yazı tipleri yerelde.

```
public/            yayınlanan site (build çıktısı + elle yazılan admin.html, assets/)
functions/api/     launch.js (herkese açık durum), reservations.js, contact.js, admin/[[path]].js
lib/api.js         ortak yardımcılar
schema.sql         D1 tabloları (9 birim, rezervasyonlar, mesajlar, ayarlar)
src/               build.py (sayfalar), content.py (teknik veri, galeri), assets.py, diagrams.py
```

## İçerik değiştirmek
- Teknik veri: `src/content.py` → `SPECS`.
- Ana sayfa kaydırmalı anlatım: `src/content.py` → `STORY`.
- Arka süspansiyon animasyonu: Fusion'dan alınan videoyu `public/assets/video/raven-arka-suspansiyon.mp4` olarak koyup build alın; Raven sayfasındaki çizim yerine video oynar (sessiz, döngülü).
- Metinler: `src/build.py` içindeki `L("Türkçe", "English")` çağrıları.
- Sonra: `python3 src/build.py`

## İlk kurulum (bir kez)
```bash
npm i -D wrangler
npx wrangler login
npx wrangler d1 create punegork            # çıkan database_id'yi wrangler.toml'a yazın
npx wrangler d1 execute punegork --remote --file=schema.sql
npx wrangler pages project create punegork --production-branch main
npx wrangler pages deploy                   # public/ + functions/ yüklenir
npx wrangler pages secret put ADMIN_TOKEN   # en az 24 karakter, rastgele
npx wrangler pages secret put IP_SALT       # rastgele uzun dize
```
Cloudflare panelinde:
1. **Pages → punegork → Settings → Bindings**: D1 `DB` → `punegork` (wrangler.toml okunmadıysa).
2. **Custom domains**: `punegork.com` ve `www.punegork.com`.
3. **Email Routing**: `info@punegork.com` adresini kendi e-postanıza yönlendirin.
4. **Zero Trust → Access → Applications**: `punegork.com/admin*` ve `punegork.com/api/admin/*` için yalnızca kendi e-postanıza izin veren bir uygulama ekleyin (ADMIN_TOKEN'a ek ikinci kat).

## Güncelleme
`python3 src/build.py && npx wrangler pages deploy`

## Yönetim paneli
`https://punegork.com/admin` → ADMIN_TOKEN ile giriş.
- Lansman başvurularını aç/kapat
- 001–009 birim durumları: Müsait / Rezerve / Üretimde / Testte / Teslim edildi (sitede anında görünür)
- Rezervasyona birim atama (birim otomatik "Rezerve" olur), durum, not, CSV, KVKK silme
- İletişim mesajları

## Sahipler ve dijital araç profili
Panelde **Sahipler** bölümünden bir birime (001–009) sahip oluşturun. Sistem bir erişim kodu ve
`https://punegork.com/sahip?k=KOD` bağlantısı üretir; bunu yalnızca sahibe iletin.
- Üretim aşaması: Sipariş → Şasi → Montaj → Elektrik → Test → Hazır → Teslim. Her değişiklik geçmişe yazılır ve sitedeki birim durumu otomatik güncellenir.
- Sürüş ayarları: panelde her satıra `Ayar: değer`.
- Servis / ayar / not kayıtları tarihli olarak eklenir.
- Sahip, profilinden topluluk etkinlikleri için katılım tercihini işaretleyebilir (panelde görünür).
- Kod sızarsa "Yeni kod üret" eskisini geçersiz kılar.

**Mevcut veritabanını güncellemek** (ilk sürümü kurduysanız): `schema.sql` tekrar çalıştırılabilir; ek olarak
`npx wrangler d1 execute punegork --remote --command "ALTER TABLE reservations ADD COLUMN config TEXT"`.

## Fiyatlar
Standart 300.000 TL, lansman serisi (9 adet) 230.000 TL: `src/content.py` başındaki sabitler.

## Yerel test
```bash
npx wrangler d1 execute punegork --local --file=schema.sql
printf 'ADMIN_TOKEN=yerel-test-anahtari-0123456789\nIP_SALT=x\n' > .dev.vars
npx wrangler pages dev
```
