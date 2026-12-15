# -*- coding: utf-8 -*-
"""Ankara Oto Tamircisi — Fiat Ducato, Peugeot Boxer, Citroën Jumper için tamir, bakım ve yol yardım.
Teyitli (kullanıcı 2026-12-03): Ankara, bu 3 model, tamir-bakım + gerekirse yol yardım.
Bekleyen: firma adı, telefon, WhatsApp, atölye adresi/ilçe. Yetkili servis DEĞİL — marka logosu kullanılmaz,
'yetkili servis', 'orijinal parça garantisi', fiyat, süre, yıl iddiası yazılmaz."""

FIRMA = {
    "ad": "Ankara Oto Tamircisi",
    "alt": "Ducato · Boxer · Jumper Servisi",
    "alan": "https://ankaraototamircisi.com.tr",
    "tel": "+905324295646",          # kullanıcı 2026-12-15
    "tel_goster": "0532 429 56 46",
    "wa": "905324295646",            # WhatsApp aynı numara varsayıldı — teyit edilecek
    "adres": "İvedik OSB 1402. Sokak No:36, Yenimahalle/Ankara",  # kullanıcı 2026-12-15
    "sokak": "İvedik OSB 1402. Sokak No:36", "ilce": "Yenimahalle",
    "gtm": "GTM-5Q555RHX", "gtag_ids": ["AW-18636866514", "G-TQ94VEZZDZ"], "aw": "AW-18636866514", "aw_tel": "8gB2CJ6Mls0dENKH4LZF", "aw_wa": "njMVCKGMls0dENKH4LZF",  # Ads 296-683-7800 (2026-12-15)
}

# slug, ad, kısa, motor/teknik not (genel, teyitli kamu bilgisi), giriş
MODELLER = [
    ("fiat-ducato-servisi", "Fiat Ducato", "Ducato",
     "Ducato; panelvan, kamyonet, minibüs ve karavan altyapısı olarak Türkiye'de en yaygın büyük ticari araçlardan biri. Yaygın motor seçenekleri Multijet ailesinden dizel motorlar.",
     "Fiat Ducato panelvan, minibüs, kamyonet ve karavanlarınız için periyodik bakım, motor, şanzıman, debriyaj, fren, yürüyen aksam ve elektrik arızalarında yanınızdayız."),
    ("peugeot-boxer-servisi", "Peugeot Boxer", "Boxer",
     "Boxer, Ducato ve Jumper ile aynı platformu paylaşan büyük ticari araç. Kasa ve şasinin büyük bölümü ortak; motor seçenekleri ise HDi / BlueHDi ailesinden dizel motorlar.",
     "Peugeot Boxer panelvan, minibüs ve kamyonetleriniz için periyodik bakım, BlueHDi motor, AdBlue ve DPF sistemleri, debriyaj, fren ve elektrik arızalarında hizmet veriyoruz."),
    ("citroen-jumper-servisi", "Citroën Jumper", "Jumper",
     "Jumper, Boxer'ın kardeş modeli; aynı platform ve büyük ölçüde aynı mekanik aksamı paylaşıyor. Motor seçenekleri HDi / BlueHDi ailesinden dizel motorlar.",
     "Citroën Jumper panelvan, minibüs ve kamyonetleriniz için periyodik bakım, motor, AdBlue ve DPF sistemleri, debriyaj, fren, yürüyen aksam ve elektrik arızalarında hizmet veriyoruz."),
]

# slug, ad, ikon, kart metni
HIZMETLER = [
    ("periyodik-bakim", "Periyodik Bakım", "bakim", "Yağ, filtre, triger/zincir kontrolü ve kilometreye göre bakım kalemleri; aracınızın yüküne ve kullanımına uygun bakım planı."),
    ("motor-tamiri", "Motor Tamiri ve Arıza Tespiti", "motor", "Çekiş kaybı, duman, ses, yağ eksiltme ve uyarı lambalarında arıza tespiti ve motor onarımı."),
    ("debriyaj-sanziman", "Debriyaj, Volan ve Şanzıman", "debriyaj", "Kaçıran debriyaj, titreşim, vites geçiş sorunları; debriyaj seti, volan ve şanzıman onarımı."),
    ("dpf-egr-adblue", "DPF, EGR ve AdBlue Sistemleri", "dpf", "Partikül filtresi, EGR ve AdBlue arızaları, emisyon uyarıları ve performans düşüşü."),
    ("fren-yuruyen-aksam", "Fren ve Yürüyen Aksam", "fren", "Balata, disk, amortisör, rotil, salıncak ve ön takım; yük taşıyan araçlarda güvenli sürüş."),
    ("elektrik-ariza", "Elektrik ve Elektronik Arızalar", "elektrik", "Marş, şarj, akü, sensör ve arıza lambaları; cihazla hata kodu okuma ve elektrik onarımı."),
    ("yol-yardim", "Yol Yardım", "yol", "Ducato, Boxer ya da Jumper'ınız yolda kaldıysa arayın; durumu değerlendirip yerinde ya da atölyede çözüm üretelim."),
]
