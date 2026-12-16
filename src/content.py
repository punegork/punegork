"""Raven verileri."""

# Fiyat sitede gösterilsin mi? Geri koymak için True yapıp build alın.
SHOW_PRICE = False

PRICE_STD_TR, PRICE_STD_EN = "300.000 TL", "TRY 300,000"
PRICE_LAUNCH_TR, PRICE_LAUNCH_EN = "230.000 TL", "TRY 230,000"
ADV_TR, ADV_EN = "70.000 TL", "TRY 70,000"
PRICE_STD, PRICE_LAUNCH = 300000, 230000
EMAIL = "info@punegork.com"

# (id_tr, id_en, başlık_tr, başlık_en, [(anahtar_tr, anahtar_en, değer_tr, değer_en)])
SPECS = [
  ("performans", "performance", "Performans", "Performance", [
    ("Tepe elektriksel güç", "Peak electrical power", "6,72 kW (9,14 PS)", "6.72 kW (9.14 PS)"),
    ("Motor torku", "Motor torque", "44 Nm", "44 Nm"),
    ("Arka tekerlek torku", "Rear wheel torque", "253 Nm", "253 Nm"),
    ("Azami hız", "Top speed", "82 km/sa<sup>1</sup>", "82 km/h<sup>1</sup>"),
    ("Toplam ağırlık", "Total weight", "65 kg", "65 kg"),
    ("Güç/ağırlık oranı", "Power-to-weight", "103 W/kg", "103 W/kg"),
  ]),
  ("menzil", "range", "Menzil", "Range", [
    ("Ekonomik sürüş", "Economy riding", "160–220 km", "160–220 km"),
    ("Asfalt kullanımı", "Tarmac riding", "85–105 km", "85–105 km"),
    ("Arazi kullanımı", "Off-road riding", "45–80 km", "45–80 km"),
  ]),
  ("batarya", "battery", "Batarya", "Battery", [
    ("Nominal gerilim", "Nominal voltage", "72 V", "72 V"),
    ("Maksimum gerilim", "Maximum voltage", "84 V", "84 V"),
    ("Kapasite", "Capacity", "50 Ah", "50 Ah"),
    ("Enerji", "Energy", "3,6 kWh", "3.6 kWh"),
    ("Hücre", "Cell", "EVE 50E 21700", "EVE 50E 21700"),
    ("Konfigürasyon", "Configuration", "20S10P", "20S10P"),
    ("Hücre sayısı", "Cell count", "200", "200"),
    ("Hücre bağlantıları", "Cell interconnects", "Bakır-nikel sandviç, tüm pakette", "Copper-nickel sandwich, throughout the pack"),
    ("Bağlantı katmanları", "Interconnect layers", "0,15 mm bakır + 0,2 mm nikel", "0.15 mm copper + 0.2 mm nickel"),
    ("BMS", "BMS", "JK BD6A20S10P akıllı BMS", "JK BD6A20S10P smart BMS"),
    ("Batarya ağırlığı", "Battery weight", "16 kg", "16 kg"),
    ("Muhafaza", "Enclosure", "Şasiye entegre alüminyum", "Chassis-integrated aluminium"),
    ("Şarj konnektörü", "Charge connector", "Anderson SB50", "Anderson SB50"),
    ("Yardımcı çıkışlar", "Auxiliary outputs", "USB-C, USB-A", "USB-C, USB-A"),
    ("Şarj süresi", "Charge time", "5 saat", "5 hours"),
  ]),
  ("guc-elektronigi", "power-electronics", "Güç elektroniği", "Power electronics", [
    ("Motor sürücüsü", "Motor controller", "Fardriver ND72260", "Fardriver ND72260"),
    ("Kontrol yöntemi", "Control method", "FOC", "FOC"),
    ("Faz akımı", "Phase current", "260 A", "260 A"),
    ("Batarya akımı", "Battery current", "80 A", "80 A"),
  ]),
  ("tahrik", "drive", "Tahrik sistemi", "Drivetrain", [
    ("Motor tipi", "Motor type", "BLDC", "BLDC"),
    ("Motor ağırlığı", "Motor weight", "9 kg", "9 kg"),
    ("Birinci kademe", "Primary stage", "22T → 40T kayış", "22T → 40T belt"),
    ("İkinci kademe", "Secondary stage", "12T → 38T 428 zincir", "12T → 38T 428 chain"),
    ("Toplam redüksiyon", "Overall reduction", "5,76 : 1", "5.76 : 1"),
    ("Jackshaft", "Jackshaft", "Salıncak pivotuyla eş eksenli", "Coaxial with the swingarm pivot"),
  ]),
  ("sasi", "chassis", "Şasi", "Chassis", [
    ("Ana gövde", "Main frame", "Çift 8 mm 6061-T6 alüminyum plaka", "Twin 8 mm 6061-T6 aluminium plates"),
    ("Salıncak", "Swingarm", "10 mm 6061-T6 alüminyum", "10 mm 6061-T6 aluminium"),
    ("Ön şasi modülü", "Front module", "Çelik", "Steel"),
    ("Kafa borusu", "Head tube", "Ø48 mm", "Ø48 mm"),
    ("Mimari", "Architecture", "Modüler, cıvatalı", "Modular, bolted"),
  ]),
  ("suspansiyon", "suspension", "Süspansiyon", "Suspension", [
    ("Ön", "Front", "Teleskopik maşa", "Telescopic fork"),
    ("Maşa seçeneği", "Fork option", "FOX 40 dönüşüm kiti", "FOX 40 conversion kit"),
    ("Arka", "Rear", "Progresif rocker ve dogbone bağlantılı", "Progressive rocker and dogbone linkage"),
    ("Arka amortisör", "Rear shock", "280 mm", "280 mm"),
    ("Link plakaları", "Link plates", "10 mm 6061-T6 alüminyum", "10 mm 6061-T6 aluminium"),
    ("Mafsallar", "Pivots", "M16", "M16"),
  ]),
  ("fren", "brakes", "Fren sistemi", "Brakes", [
    ("Ön disk", "Front disc", "240 mm", "240 mm"),
    ("Arka disk", "Rear disc", "240 mm", "240 mm"),
  ]),
  ("supermoto", "supermoto", "Supermoto", "Supermoto", [
    ("Ön jant", "Front rim", "1.60 × 16\"", "1.60 × 16\""),
    ("Arka jant", "Rear rim", "1.85 × 16\"", "1.85 × 16\""),
    ("Lastik", "Tyre", "2.50-16", "2.50-16"),
    ("Jant tipi", "Rim type", "Telli", "Spoked"),
  ]),
  ("off-road", "off-road", "Off-Road", "Off-Road", [
    ("Jant", "Rims", "17 inç telli", "17-inch spoked"),
    ("Lastik", "Tyres", "Dişli arazi lastiği", "Knobby off-road tyres"),
  ]),
  ("garanti", "warranty", "Garanti ve parça", "Warranty and parts", [
    ("Üretici garantisi", "Manufacturer warranty", "1 yıl", "1 year"),
    ("Yasal tüketici hakları", "Statutory consumer rights", "Garantiden bağımsız olarak saklıdır", "Preserved, independent of the warranty"),
    ("Raven'a özel parçalar", "Raven-specific parts", "Türkiye'de üretilir", "Made in Türkiye"),
    ("Yedek parça temini", "Spare parts supply", "Yurt içinden, ithalat beklemeden", "Domestic, no import lead time"),
    ("Mekanik tasarım", "Mechanical design", "Özgün, Punegork'a ait", "Original, owned by Punegork"),
  ]),
  ("kisisellestirme", "personalisation", "Kişiselleştirme", "Personalisation", [
    ("Gövde kapakları", "Side covers", "Sağ ve sol, kişiselleştirilebilir", "Left and right, personalisable"),
    ("Yazı ve grafik", "Lettering and graphics", "İsme özel", "Personalised"),
    ("Parçalar", "Parts", "Raven'a özel performans ve estetik", "Raven-specific performance and styling"),
  ]),
  ("kullanim", "use", "Kullanım", "Intended use", [
    ("Sınıf", "Category", "Off-road e-bike", "Off-road e-bike"),
    ("Kullanım alanı", "Where to ride", "Arazi, pist ve özel alan", "Off-road terrain, tracks and private land"),
    ("Trafik tescili", "Road registration", "Kapsam dışı, off-road sınıfı", "Not applicable, off-road category"),
  ]),
]

SPEC_NOTES = [
  ("Azami hız; sürücü ağırlığına ve sürüş koşullarına bağlı olarak artabilir veya azalabilir.",
   "Top speed may rise or fall depending on rider weight and riding conditions."),
]
WARRANTY_YEARS = 1

# Ana sayfa kaydırmalı anlatım: (görsel, başlık_tr, başlık_en, metin_tr, metin_en)
STORY = [
  ("story-raven", "Raven", "Raven",
   "65 kg. 6,72 kW tepe güç. 72 V. Modüler alüminyum şasi üzerinde, tavizsiz.",
   "65 kg. 6.72 kW peak power. 72 V. Built on a modular aluminium chassis, without compromise."),
  ("story-drive", "Jackshaft", "Jackshaft",
   "Kayış ve zincir, salıncak pivotunda tek eksende buluşturulmuştur. Süspansiyon ne kadar çalışırsa çalışsın zincir gerginliği sabittir.",
   "Belt and chain meet on a single axis at the swingarm pivot. However hard the suspension works, chain tension stays constant."),
  ("story-linkage", "Progresif link", "Progressive linkage",
   "280 mm amortisör, rocker ve dogbone ile yönetilmektedir. İlk darbede yumuşak, sert inişte dirençli.",
   "Rocker and dogbone control the 280 mm shock. Supple on the first hit, firm on hard landings."),
  ("story-battery", "72 V · 3,6 kWh", "72 V · 3.6 kWh",
   "200 EVE 50E hücre, 20S10P, baştan sona bakır-nikel sandviç bağlantı, JK BD6A20S10P BMS. Şasinin merkezinde, alçakta.",
   "200 EVE 50E cells in 20S10P, copper-nickel sandwich interconnects throughout, JK BD6A20S10P BMS. Low and central in the chassis."),
  ("story-head", "Çelik ön modül", "Steel front module",
   "Kaynaklı çelik ön modül, alüminyum gövdeye cıvatayla bağlanmıştır. Ø48 kafa borusu, 240 mm disk.",
   "A welded steel front module bolts to the aluminium frame. Ø48 head tube, 240 mm disc."),
  ("story-top", "Modüler şasi", "Modular chassis",
   "Çift 8 mm 6061-T6 plaka, tamamen cıvatalı. Her parça tek başına değiştirilebilir.",
   "Twin 8 mm 6061-T6 plates, fully bolted. Every part replaces on its own."),
]

# Renk seçenekleri: (dosya adı, ad_tr, ad_en, örnek renk)  — görseller: assets/img/r/renk-<ad>-<yan|capraz>-<w>.webp
COLORS = [
  ("grafit", "Grafit Metalik", "Graphite Metallic", "#4b4d52"),
  ("cyber-sari", "Cyber Sarı", "Cyber Yellow", "#e2c200"),
  ("yakut", "Yakut", "Ruby", "#7c111b"),
  ("orkide-naz", "Orkide Naz", "Orkide Naz", "#7a52a6"),
  ("petrol", "Petrol", "Petrol", "#11474f"),
  ("haki", "Haki", "Khaki", "#565b3b"),
  ("beyaz", "Beyaz", "White", "#e6e6e1"),
  ("asit-yesili", "Asit Yeşili", "Acid Green", "#8bc400"),
  ("fluo-turuncu", "Fluo Turuncu", "Fluo Orange", "#ff5b0a"),
]
COLOR_DEFAULT = "orkide-naz"
