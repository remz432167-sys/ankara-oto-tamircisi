# -*- coding: utf-8 -*-
"""Ankara Oto Tamircisi (Ducato · Boxer · Jumper) — statik site üretici. Çalıştır: python -I _kaynak/build.py"""
import datetime, html, json, shutil, sys
from pathlib import Path
from urllib.parse import quote

KAYNAK = Path(__file__).resolve().parent
KOK = KAYNAK.parent
sys.path.insert(0, str(KAYNAK))
from veri import FIRMA, MODELLER, HIZMETLER  # noqa: E402
from metin import HIZMET_METIN, ORTAK, ANA_SSS, UC  # noqa: E402
import ilce as IL  # noqa: E402
from PIL import Image, ImageOps  # noqa: E402

E = html.escape
ALAN = FIRMA["alan"].rstrip("/")
TEL, TELG = FIRMA["tel"], FIRMA["tel_goster"]
WA = f"https://wa.me/{FIRMA['wa']}?text={quote('Merhaba, Ducato/Boxer/Jumper aracım için bilgi almak istiyorum.')}" if FIRMA["wa"] else ""
TASLAK = not TEL           # telefon gelene kadar noindex
KORU = {"_kaynak", ".git", ".gitignore", "README.md"}
SURUM = "2"
GEN = (480, 800, 1400)
FOTO, LOGO = {}, None
FOTO_ALT = {"kapak": "Kaldırıcıdaki büyük ticari van üzerinde çalışan usta", "motor": "Dizel ticari van motorunda çalışan usta ve arıza tespit cihazı",
            "yol": "Yol kenarında arızalanan büyük ticari vana yol yardım",
            "boxer": "Atölyede kaputu açık beyaz büyük ticari van üzerinde çalışan usta",
            "boxer-bakim": "Ticari van motorunda tork anahtarıyla bakım yapan usta",
            "jumper": "Gri ticari vanda arıza tespit cihazıyla kontrol yapan usta"}
# hizmet sayfası: (açılış görseli, yan görsel)
HIZMET_FOTO = {"periyodik-bakim": ("boxer-bakim", "kapak"), "motor-tamiri": ("motor", "jumper"), "debriyaj-sanziman": ("kapak", "motor"),
               "dpf-egr-adblue": ("jumper", "motor"), "fren-yuruyen-aksam": ("boxer", "kapak"), "elektrik-ariza": ("jumper", "boxer-bakim"),
               "yol-yardim": ("yol", "kapak")}
# model sayfası: (açılış görseli, yan görsel)
MODEL_FOTO = {"fiat-ducato-servisi": ("kapak", "motor"), "peugeot-boxer-servisi": ("boxer", "boxer-bakim"), "citroen-jumper-servisi": ("jumper", "motor")}


def gorseller():
    global LOGO
    kl, hd = KAYNAK / "foto", KOK / "img"
    hd.mkdir(exist_ok=True)
    for ad in FOTO_ALT:
        b = sorted(kl.glob(ad + ".*"))
        if not b:
            continue
        im = ImageOps.exif_transpose(Image.open(b[0])).convert("RGB")
        FOTO[ad] = im.size
        for g in GEN:
            k = im if im.width <= g else im.resize((g, round(im.height * g / im.width)), Image.LANCZOS)
            k.save(hd / f"{ad}-{g}.webp", "WEBP", quality=78, method=6)
        if ad == "kapak":
            ImageOps.fit(im, (1200, 630), Image.LANCZOS).save(hd / "paylasim.jpg", "JPEG", quality=82)
    if (kl / "logo.png").exists():
        im = Image.open(kl / "logo.png").convert("RGBA")
        k = im.resize((440, round(im.height * 440 / im.width)), Image.LANCZOS)
        k.save(hd / "logo.webp", "WEBP", quality=92); k.save(hd / "logo.png", optimize=True)
        LOGO = k.size
    if (kl / "simge.png").exists():
        im = Image.open(kl / "simge.png").convert("RGBA")
        im.resize((180, 180), Image.LANCZOS).save(KOK / "apple-touch-icon.png")
        im.resize((48, 48), Image.LANCZOS).save(KOK / "favicon.png")


def resim(ad, sizes="(max-width: 800px) 100vw, 50vw", oncelik=False, alt=None):
    if ad not in FOTO:
        return ""
    w, h = FOTO[ad]
    gor, par = set(), []
    for g in GEN:
        if min(g, w) not in gor:
            gor.add(min(g, w)); par.append(f"/img/{ad}-{g}.webp {min(g, w)}w")
    yuk = 'fetchpriority="high"' if oncelik else 'loading="lazy"'
    return (f'<img src="/img/{ad}-800.webp" srcset="{", ".join(par)}" sizes="{sizes}" width="{w}" height="{h}" '
            f'alt="{E(FOTO_ALT[ad] if alt is None else alt)}" {yuk} decoding="async">')


def svg(d, vb="0 0 24 24"):
    return f'<svg viewBox="{vb}" aria-hidden="true">{d}</svg>'


I_TEL = svg('<path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1l-2.3 2.2z"/>')
I_WA = svg('<path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2c0 1.3.9 2.5 1 2.7.1.2 1.9 2.9 4.6 4 1.7.7 2.4.8 3.2.7.5-.1 1.5-.6 1.8-1.2.2-.6.2-1.1.1-1.2l-.5-.3z"/>')
S = 'fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"'
IKON = {
    "bakim": svg(f'<path {S} d="M7 3h10l-1 5H8zM8 8v3a4 4 0 0 0 8 0V8M12 15v6M9 21h6"/>'),
    "motor": svg(f'<path {S} d="M4 10h3l2-3h6v3h3l2 2v5h-2v2h-4l-2-2H9l-2 2H4zM2 12v4"/>'),
    "debriyaj": svg(f'<circle {S} cx="12" cy="12" r="8"/><circle {S} cx="12" cy="12" r="3"/><path {S} d="M12 4v5M12 15v5M4 12h5M15 12h5"/>'),
    "dpf": svg(f'<path {S} d="M3 9h4l2-2h6l2 2h4v6h-4l-2 2H9l-2-2H3z"/><path {S} d="M9 10v4M12 10v4M15 10v4"/>'),
    "fren": svg(f'<circle {S} cx="12" cy="12" r="9"/><circle {S} cx="12" cy="12" r="4"/><path {S} d="M5 6a9 9 0 0 1 4-3"/>'),
    "elektrik": svg(f'<path {S} d="M13 2 4 14h7l-1 8 9-12h-7z"/>'),
    "yol": svg(f'<path {S} d="M12 3 3 20h18zM12 10v4M12 17v.5"/>'),
}
I_VAN = svg('<path d="M3 7h11l4 4h3v6h-2a2.5 2.5 0 0 0-5 0H9a2.5 2.5 0 0 0-5 0H3z" fill="currentColor"/><circle cx="6.5" cy="17.5" r="1.8" fill="currentColor"/><circle cx="16.5" cy="17.5" r="1.8" fill="currentColor"/>')


def cta(ek=""):
    if TEL:
        t = f'<a class="ot-b ot-b--tel" href="tel:{TEL}">{I_TEL}<span>{TELG}</span></a>'
    else:
        t = f'<a class="ot-b ot-b--tel" href="/iletisim/">{I_TEL}<span>Hemen Arayın</span></a>'
    w = f'<a class="ot-b ot-b--wa" href="{WA}" target="_blank" rel="noopener">{I_WA}<span>WhatsApp</span></a>' if WA else ""
    return f'<div class="ot-cta {ek}">{t}{w}</div>'


MENU = [("/", "Ana Sayfa"), ("/hizmetler/", "Hizmetler"), ("/fiat-ducato-servisi/", "Ducato"), ("/peugeot-boxer-servisi/", "Boxer"),
        ("/citroen-jumper-servisi/", "Jumper"), ("/yol-yardim/", "Yol Yardım"), ("/blog/", "Blog"), ("/iletisim/", "İletişim")]


def logo_html():
    if LOGO:
        return f'<a class="ot-logo ot-logo--img" href="/"><img src="/img/logo.webp" width="{LOGO[0]}" height="{LOGO[1]}" alt="{E(FIRMA["ad"])}"></a>'
    return f'<a class="ot-logo" href="/"><i>{I_VAN}</i><span><b>{E(FIRMA["ad"])}</b><small>{E(FIRMA["alt"])}</small></span></a>'


def ust(aktif):
    ac = ' aria-current="page"'
    m = "".join(f'<a href="{u}"{ac if u == aktif else ""}>{a}</a>' for u, a in MENU)
    tel = f'<a class="ot-ust-tel" href="tel:{TEL}">{I_TEL}<span>{TELG}</span></a>' if TEL else ""
    return f'''<div class="ot-serit-ust"><div class="ot-k"><b>Fiat Ducato · Peugeot Boxer · Citroën Jumper</b> — tamir, bakım ve yol yardım · Ankara</div></div>
<header class="ot-ust"><div class="ot-k ot-ust-ic">{logo_html()}<nav id="ot-menu" class="ot-menu">{m}</nav>{tel}
<button class="ot-burger" aria-label="Menü" aria-expanded="false" aria-controls="ot-menu"><span></span><span></span><span></span></button></div></header>'''


def alt():
    hz = "".join(f'<li><a href="/{s}/">{E(a)}</a></li>' for s, a, *_ in HIZMETLER)
    md = "".join(f'<li><a href="/{s}/">{E(a)} Servisi</a></li>' for s, a, *_ in MODELLER)
    tel = f'<p class="ot-alt-tel"><a href="tel:{TEL}">{TELG}</a></p>' if TEL else ""
    adr = f"<p>{E(FIRMA['adres'])}</p>" if FIRMA["adres"] else ""
    mob = ""
    if TEL or WA:
        mob = '<div class="ot-mobil">' + (f'<a href="tel:{TEL}">{I_TEL}<span>Ara</span></a>' if TEL else "") + (f'<a class="ot-mobil-wa" href="{WA}" target="_blank" rel="noopener">{I_WA}<span>WhatsApp</span></a>' if WA else "") + "</div>"
    return f'''<footer class="ot-alt"><div class="ot-k ot-alt-grid">
<div><p class="ot-alt-ad">{E(FIRMA["ad"])}</p><p>Ankara'da Fiat Ducato, Peugeot Boxer ve Citroën Jumper için tamir, bakım ve yol yardım.</p>{tel}{adr}</div>
<div><h2>Modeller</h2><ul>{md}</ul></div><div><h2>Hizmetler</h2><ul>{hz}</ul></div>
<div><h2>Kurumsal</h2><ul><li><a href="/hakkimizda/">Hakkımızda</a></li><li><a href="/iletisim/">İletişim</a></li><li><a href="/hizmetler/">Tüm hizmetler</a></li><li><a href="/blog/">Ankara ilçeleri</a></li></ul></div></div>
<div class="ot-k ot-alt-son">© {E(FIRMA["ad"])} · Bağımsız özel servis; Fiat, Peugeot ve Citroën'in yetkili servisi değildir. Marka ve model adları, hizmet verilen araçları belirtmek amacıyla kullanılmıştır.</div></footer>{mob}'''


def gtm_bas():
    g = FIRMA.get("gtm", "")
    return (f"<script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','{g}');</script>") if g else ""


def gtm_govde():
    g = FIRMA.get("gtm", "")
    return f'<noscript><iframe src="https://www.googletagmanager.com/ns.html?id={g}" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>' if g else ""


def gtag():
    ids = [i for i in FIRMA.get("gtag_ids", []) if i]
    if not ids:
        return ""
    aw, lt, lw = FIRMA.get("aw", ""), FIRMA.get("aw_tel", ""), FIRMA.get("aw_wa", "")
    conf = "".join(f"gtag('config','{i}');" for i in ids)
    d = ""
    if aw and (lt or lw):
        d = (f"document.addEventListener('click',function(e){{var a=e.target.closest('a');if(!a)return;var h=a.getAttribute('href')||'';"
             f"var l=h.indexOf('tel:')===0?'{lt}':(h.indexOf('wa.me/')>-1?'{lw}':'');if(l)gtag('event','conversion',{{send_to:'{aw}/'+l,value:1,currency:'TRY'}});}});")
    return (gtm_bas() + f'<script async src="https://www.googletagmanager.com/gtag/js?id={ids[0]}"></script>'
            f"<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());{conf}{d}</script>")


ISL = f"{ALAN}/#isletme"


def isletme():
    d = {"@type": "AutoRepair", "@id": ISL, "name": FIRMA["ad"], "url": ALAN + "/",
         "address": {"@type": "PostalAddress", **({"streetAddress": FIRMA["sokak"]} if FIRMA.get("sokak") else {}),
                     "addressLocality": FIRMA.get("ilce") or "Ankara", "addressRegion": "Ankara", "addressCountry": "TR"},
         "areaServed": {"@type": "City", "name": "Ankara"},
         "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": a, "url": f"{ALAN}/{s}/"}} for s, a, *_ in HIZMETLER]}
    if TEL:
        d["telephone"] = TEL
    if "kapak" in FOTO:
        d["image"] = f"{ALAN}/img/paylasim.jpg"
    if LOGO:
        d["logo"] = f"{ALAN}/img/logo.png"
    return d


def sss(lst):
    return "".join(f'<details class="ot-sss"><summary>{E(s)}</summary><p>{E(c)}</p></details>' for s, c in lst)


def sss_ld(lst):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": s, "acceptedAnswer": {"@type": "Answer", "text": c}} for s, c in lst]}


def yol_html(yol):
    return '<nav class="ot-yol" aria-label="Sayfa yolu"><ol class="ot-k">' + "".join(
        f'<li><a href="{u}">{E(a)}</a></li>' if u else f'<li aria-current="page">{E(a)}</li>' for a, u in yol) + "</ol></nav>"


def yol_ld(yol, url):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i, "name": a, "item": ALAN + (u or url)} for i, (a, u) in enumerate(yol, 1)]}


SAYFA = []
ILCE_KELIME = []

TABLO = ('<h3>Üç modelin karşılaştırması</h3><div class="ot-tablo"><table><thead><tr><th scope="col">Model</th><th scope="col">Platform</th>'
         '<th scope="col">Yaygın motor ailesi</th><th scope="col">Versiyonlar</th></tr></thead><tbody>'
         '<tr><th scope="row"><a href="/fiat-ducato-servisi/">Fiat Ducato</a></th><td>Ortak büyük ticari platform</td><td>Multijet dizel</td><td>Panelvan, minibüs, kamyonet, karavan altyapısı</td></tr>'
         '<tr><th scope="row"><a href="/peugeot-boxer-servisi/">Peugeot Boxer</a></th><td>Ortak büyük ticari platform</td><td>HDi / BlueHDi dizel</td><td>Panelvan, minibüs, kamyonet</td></tr>'
         '<tr><th scope="row"><a href="/citroen-jumper-servisi/">Citroën Jumper</a></th><td>Ortak büyük ticari platform</td><td>HDi / BlueHDi dizel</td><td>Panelvan, minibüs, kamyonet</td></tr>'
         '</tbody></table></div>')


GUNCEL = datetime.date.today().isoformat()


def yaz(url, title, desc, govde, aktif="", ld=None, noindex=False):
    noindex = noindex or TASLAK
    if len(title) > 70 and title.endswith(" | " + FIRMA["ad"]):
        title = title[: -len(" | " + FIRMA["ad"])]
    sayfa_ld = {"@type": "WebPage", "@id": ALAN + url + "#sayfa", "url": ALAN + url, "name": title, "inLanguage": "tr",
                "isPartOf": {"@id": ALAN + "/#site"}, "about": {"@id": ISL}, "dateModified": GUNCEL}
    ld = [sayfa_ld] + (ld or [])
    graf = json.dumps({"@context": "https://schema.org", "@graph": [isletme()] + (ld or [])}, ensure_ascii=False, separators=(",", ":"))
    og = f'<meta property="og:image" content="{ALAN}/img/paylasim.jpg">' if "kapak" in FOTO else ""
    rob = "noindex,nofollow" if noindex else "index,follow,max-image-preview:large"
    s = f'''<!doctype html>
<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><meta name="robots" content="{rob}">
<link rel="canonical" href="{ALAN}{url}"><meta name="theme-color" content="#0b1b33">
<meta property="og:type" content="website"><meta property="og:locale" content="tr_TR"><meta property="og:site_name" content="{E(FIRMA['ad'])}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{ALAN}{url}">{og}
<meta name="geo.region" content="TR-06"><meta name="geo.placename" content="Ankara">
<link rel="icon" href="/favicon.png" type="image/png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/fonts/bricolage-latin.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="/ot.css?v={SURUM}">
<script type="application/ld+json">{graf}</script>{gtag()}
</head><body>{gtm_govde()}
{ust(aktif)}
<main>{govde}</main>
{alt()}
<script src="/ot.js?v={SURUM}" defer></script>
</body></html>'''
    h = KOK / url.strip("/") / "index.html" if url.endswith("/") else KOK / url.lstrip("/")
    h.parent.mkdir(parents=True, exist_ok=True)
    h.write_text(s, encoding="utf-8")
    if url != "/404.html":
        SAYFA.append(url)


# ---------------------------------------------------------------- bloklar
def hero(h1, giris, etiket="", foto=None, buyuk=False):
    f = ""
    if foto and foto in FOTO:
        f = f'<figure class="ot-hero-foto">{resim(foto, "(max-width: 900px) 100vw, 560px", True)}<figcaption>Temsili görsel</figcaption></figure>'
    et = f'<p class="ot-etiket">{E(etiket)}</p>' if etiket else ""
    modeller = "".join(f'<a href="/{s}/">{E(k)}</a>' for s, a, k, *_ in MODELLER)
    return f'''<section class="ot-hero{' ot-hero--buyuk' if buyuk else ''}"><div class="ot-k ot-hero-ic{' ot-hero-ic--iki' if f else ''}"><div>{et}<h1>{E(h1)}</h1><p class="ot-lead">{E(giris)}</p>{cta()}
<div class="ot-model-cip"><span>Uzmanlık:</span>{modeller}</div></div>{f}</div></section>'''


def model_kartlari(baslik="Bu üç modelde uzmanız"):
    k = "".join(f'''<a class="ot-model" href="/{s}/"><span class="ot-model-no">0{i}</span><h3>{E(a)}</h3><p>{E(g)}</p><span class="ot-ok">Servis sayfası →</span></a>'''
                for i, (s, a, kisa, n, g) in enumerate(MODELLER, 1))
    return (f'<section class="ot-bolum ot-bolum--koyu"><div class="ot-k"><p class="ot-ust-baslik">Uzmanlık alanımız</p><h2>{E(baslik)}</h2>'
            f'<p class="ot-bolum-alt">Fiat Ducato, Peugeot Boxer ve Citroën Jumper aynı platformu paylaşan kardeş araçlar. Uzmanlığımız bu üç model.</p><div class="ot-modeller">{k}</div></div></section>')


def hizmet_kartlari(baslik="Hizmetlerimiz", haric=None):
    k = "".join(f'<a class="ot-hz" href="/{s}/"><i>{IKON[i]}</i><h3>{E(a)}</h3><p>{E(m)}</p></a>' for s, a, i, m in HIZMETLER if s != haric)
    return f'<section class="ot-bolum"><div class="ot-k"><p class="ot-ust-baslik">Ne yapıyoruz?</p><h2>{E(baslik)}</h2><div class="ot-hzler">{k}</div></div></section>'


ADIM = [("Arayın ya da yazın", "Aracın modelini, yaklaşık yılını, kilometresini ve şikâyetinizi anlatın; uyarı lambalarının fotoğrafını gönderin."),
        ("Teşhis", "Aracınızı kontrol edip arıza tespitini yapıyor, yapılacak işlemleri ve maliyeti baştan konuşuyoruz."),
        ("Onarım ve teslim", "Onayınızla onarımı yapıyor, yapılan işlemleri anlatarak aracınızı teslim ediyoruz.")]


def adimlar():
    k = "".join(f'<li><b>{i}</b><h3>{E(a)}</h3><p>{E(m)}</p></li>' for i, (a, m) in enumerate(ADIM, 1))
    return f'<section class="ot-bolum ot-bolum--zemin"><div class="ot-k"><p class="ot-ust-baslik">Süreç</p><h2>Nasıl çalışıyoruz?</h2><ol class="ot-adim">{k}</ol></div></section>'


def foto_bolum(foto, baslik, ps, liste=None, ters=False):
    if foto not in FOTO:
        return ""
    l = ('<ul class="ot-tik">' + "".join(f"<li>{E(x)}</li>" for x in liste) + "</ul>") if liste else ""
    return (f'<section class="ot-bolum"><div class="ot-k ot-fb{" ot-fb--ters" if ters else ""}"><figure class="ot-fb-foto">{resim(foto, "(max-width: 900px) 100vw, 50vw")}'
            f'<figcaption>Temsili görsel</figcaption></figure><div><h2>{E(baslik)}</h2>{"".join(f"<p>{E(p)}</p>" for p in ps)}{l}{cta()}</div></div></section>')


def bant(b="Ducato, Boxer ya da Jumper'ınızda sorun mu var?", m="Arayın ya da yazın; aracınızı dinleyelim, doğru çözümü birlikte planlayalım."):
    return f'<section class="ot-bant"><div class="ot-k"><h2>{E(b)}</h2><p>{E(m)}</p>{cta("ot-cta--orta")}</div></section>'


def iki_kolon(metin, yan_ek=""):
    tel = f'<p><a href="tel:{TEL}">{TELG}</a></p>' if TEL else "<p>Telefon ve WhatsApp için iletişim sayfasına bakın.</p>"
    return f'''<section class="ot-bolum"><div class="ot-k ot-iki"><article class="ot-metin">{metin}</article>
<aside class="ot-yan"><div class="ot-kutu ot-kutu--koyu"><h2>Hemen ulaşın</h2>{tel}{cta("ot-cta--dik")}</div>{yan_ek}</aside></div></section>'''


def yan_listeler(haric_h=None, haric_m=None):
    md = "".join(f'<li><a href="/{s}/">{E(a)}</a></li>' for s, a, *_ in MODELLER if s != haric_m)
    hz = "".join(f'<li><a href="/{s}/">{E(a)}</a></li>' for s, a, *_ in HIZMETLER if s != haric_h)
    return f'<div class="ot-kutu"><h2>Modeller</h2><ul>{md}</ul></div><div class="ot-kutu"><h2>Hizmetler</h2><ul>{hz}</ul></div>'


# ---------------------------------------------------------------- sayfalar
def ana():
    b1 = foto_bolum("motor", "Önce doğru teşhis, sonra onarım", [
        "Aynı belirti farklı arızalardan kaynaklanabilir. Çekiş kaybı turbodan, enjektörden, EGR'den ya da DPF'den; zor çalışma aküden, kızdırma sisteminden ya da yakıt beslemesinden olabilir. Bu yüzden önce arıza kodlarını ve canlı verileri okuyor, ardından mekanik kontrollerle sorunun kaynağını netleştiriyoruz.",
        "Parça değiştirmeden önce teşhisi kesinleştirmek, gereksiz masrafın ve aracın tekrar tekrar servise gelmesinin önüne geçer. Yapılacak işlemleri ve maliyeti onarıma başlamadan önce sizinle konuşuyoruz."],
        ["Hata kodu okuma ve canlı veri analizi", "Mekanik kontrollerle teşhisi doğrulama", "İşlem ve maliyeti baştan konuşma"])
    b2 = foto_bolum("yol", "Yolda kaldıysanız arayın", [
        "Ducato, Boxer ya da Jumper'ınız yolda kaldıysa önce güvenliğinizi sağlayın, ardından bizi arayın. Belirtileri dinleyip aracın yerinde çalıştırılıp çalıştırılamayacağını ya da atölyeye getirilmesi gerekip gerekmediğini birlikte belirliyoruz.",
        "Ticari araç durduğunda iş de durur. Amacımız aracınızı en kısa sürede güvenli şekilde yeniden yola çıkarmak."],
        ["Telefonda ön değerlendirme", "Gerekirse yerinde müdahale", "Gerekirse atölyeye çekici ile getirme planı"], ters=True)
    metin = (f"<h2>Ankara'da Ducato, Boxer ve Jumper servisi</h2>"
             f"<p>{E(FIRMA['ad'])} olarak Ankara'da Fiat Ducato, Peugeot Boxer ve Citroën Jumper için tamir, bakım ve yol yardım hizmeti veriyoruz. Bu üç model aynı platformu ve büyük ölçüde ortak mekanik aksamı paylaşan kardeş araçlar. Panelvan, minibüs, kamyonet ve karavan altyapılı versiyonlarıyla Türkiye'de en yaygın büyük ticari araçlar arasında yer alıyorlar.</p>"
             f"<p>Bu üç modele odaklanmak, sık karşılaşılan arızaları daha hızlı tanımamızı ve doğru çözümü daha çabuk üretmemizi sağlıyor. Periyodik bakımdan motor ve şanzıman onarımına, DPF, EGR ve AdBlue sistemlerinden fren, yürüyen aksam ve elektrik arızalarına kadar aracınızın ihtiyaç duyduğu işlemleri tek noktada planlıyoruz.</p>"
             + TABLO +
             f"<p>Yetkili servis değiliz; bu üç modele odaklanan bağımsız bir oto tamir atölyesiyiz. Aracınızın durumuna göre yapılacak işlemleri ve maliyeti onarıma başlamadan önce sizinle konuşuyoruz.</p>")
    g = (hero("Ducato, Boxer ve Jumper Tamir, Bakım ve Yol Yardım",
              f"{FIRMA['ad']}, Ankara'da Fiat Ducato, Peugeot Boxer ve Citroën Jumper tamiri, bakımı ve yol yardımı yapan bağımsız bir oto tamir atölyesidir. Periyodik bakım, motor, debriyaj, DPF-AdBlue, fren ve elektrik arızalarına bakıyoruz.",
              "Ankara · Bağımsız özel servis", "kapak", True)
         + model_kartlari() + hizmet_kartlari() + b1
         + f'<section class="ot-bolum ot-bolum--zemin"><div class="ot-k ot-metin ot-metin--orta">{metin}</div></section>'
         + adimlar() + b2
         + f'<section class="ot-bolum"><div class="ot-k ot-metin ot-metin--orta"><h2>Sık sorulan sorular</h2>{sss(ANA_SSS)}</div></section>' + bant())
    yaz("/", "Ankara Ducato, Boxer, Jumper Servisi | Ankara Oto Tamircisi",
        "Ankara'da Fiat Ducato, Peugeot Boxer ve Citroën Jumper için tamir, periyodik bakım, motor, debriyaj, DPF-AdBlue, fren, elektrik arızaları ve yol yardım.",
        g, "/", [sss_ld(ANA_SSS), {"@type": "WebSite", "@id": ALAN + "/#site", "url": ALAN + "/", "name": FIRMA["ad"], "inLanguage": "tr"},
                 yol_ld([("Ana Sayfa", None)], "/")])


def hizmetler_sayfa():
    yol = [("Ana Sayfa", "/"), ("Hizmetler", None)]
    m = (f"<p>{E(UC)} için verdiğimiz tüm hizmetler aşağıda. Her hizmetin sayfasında belirtileri, nasıl çalıştığımızı ve sık sorulan soruları bulabilirsiniz.</p>"
         "<p>Aracınızdaki sorunun hangi başlığa girdiğinden emin değilseniz sorun değil; belirtileri anlatın, birlikte değerlendirelim.</p>")
    g = yol_html(yol) + hero("Ducato, Boxer ve Jumper Hizmetlerimiz", "Periyodik bakımdan yol yardıma, bu üç model için ihtiyaç duyduğunuz tüm işlemler.", "", "boxer") \
        + f'<section class="ot-bolum"><div class="ot-k ot-metin ot-metin--orta">{m}</div></section>' + hizmet_kartlari("Tüm hizmetler") + model_kartlari() + adimlar() + bant()
    yaz("/hizmetler/", "Ducato, Boxer, Jumper Tamir ve Bakım Hizmetleri | Ankara Oto Tamircisi",
        "Ankara'da Fiat Ducato, Peugeot Boxer ve Citroën Jumper için periyodik bakım, motor, debriyaj, DPF-EGR-AdBlue, fren, elektrik ve yol yardım hizmetleri.",
        g, "/hizmetler/", [yol_ld(yol, "/hizmetler/")])


def hizmet(s, ad, ik, kart):
    m = HIZMET_METIN[s]
    url = f"/{s}/"
    yol = [("Ana Sayfa", "/"), ("Hizmetler", "/hizmetler/"), (ad, None)]
    metin = "".join(f"<h2>{E(b)}</h2><p>{E(p)}</p>" for b, p in m["bolumler"] + ORTAK) + f"<h2>Sık sorulan sorular</h2>{sss(m['sss'])}"
    hf, foto = HIZMET_FOTO.get(s, ("kapak", "motor"))
    yf = f'<figure class="ot-yan-foto">{resim(foto, "(max-width: 900px) 100vw, 320px")}<figcaption>Temsili görsel</figcaption></figure>' if foto in FOTO else ""
    g = yol_html(yol) + hero(m["h1"], m["giris"], "Ducato · Boxer · Jumper", hf) + iki_kolon(metin, yf + yan_listeler(haric_h=s)) + adimlar() + bant()
    yaz(url, m["title"], m["desc"], g, "/yol-yardim/" if s == "yol-yardim" else "/hizmetler/",
        [yol_ld(yol, url), sss_ld(m["sss"]), {"@type": "Service", "name": m["h1"], "serviceType": ad, "provider": {"@id": ISL}, "areaServed": {"@type": "City", "name": "Ankara"}, "url": ALAN + url}])


MODEL_HZ = {
    "periyodik-bakim": "{m} için kilometreye ve kullanım koşuluna göre yağ, filtre, triger ve fren kontrollerini içeren periyodik bakım yapıyoruz. Yük ya da yolcu taşıyan araçlarda ağır kullanım koşullarını dikkate alarak bakım aralığını birlikte planlıyoruz.",
    "motor-tamiri": "{m} motorunda çekiş kaybı, duman, ses, yağ eksiltme ve arıza lambası gibi şikâyetlerde önce hata kodlarını ve canlı verileri okuyor, ardından mekanik kontrollerle arızanın kaynağını netleştiriyoruz.",
    "debriyaj-sanziman": "{m} gibi yük taşıyan ve sık kalkış yapan araçlarda debriyaj ve volan en çok yıpranan parçalar arasında. Kaçıran debriyaj, kalkışta titreme ve vites geçiş sorunlarında debriyaj, volan ve şanzımanı birlikte değerlendiriyoruz.",
    "dpf-egr-adblue": "{m}'ın yeni nesil dizel sürümlerinde DPF, EGR ve AdBlue sistemleri performansı doğrudan etkiliyor. Emisyon uyarıları ve çekiş kaybında sistemi kapatmak yerine arızanın gerçek nedenini bulup düzgün çalışır hale getiriyoruz.",
    "fren-yuruyen-aksam": "{m}'ın yüklü kullanımında balata, disk, amortisör ve ön takım parçaları daha hızlı yıpranabiliyor. Ses, titreme, çekme ve düzensiz lastik aşınmasında fren ve yürüyen aksamı birlikte kontrol ediyoruz.",
    "elektrik-ariza": "{m}'da marş, şarj, akü, sensör ve kızdırma sistemi arızalarını arıza tespit cihazı ve ölçümlerle buluyor; aydınlatma ve ek donanım arızalarını da onarıyoruz.",
    "yol-yardim": "{m}'ınız yolda kaldıysa arayın. Belirtileri dinleyip aracın yerinde çalıştırılıp çalıştırılamayacağını ya da atölyeye getirilmesi gerekip gerekmediğini birlikte belirliyoruz.",
}


def model(s, ad, kisa, not_, giris):
    url = f"/{s}/"
    yol = [("Ana Sayfa", "/"), (f"{ad} Servisi", None)]
    hz = "".join(f'<h3><a href="/{hs}/">{E(ad)} {E(ha.lower() if hs != "yol-yardim" else "yol yardım")}</a></h3><p>{E(MODEL_HZ[hs].format(m=ad))}</p>'
                 for hs, ha, *_ in HIZMETLER)
    hz = hz.replace(f"{ad} periyodik bakım", f"{ad} periyodik bakım")
    S_ = [(f"{ad} bakımı ne sıklıkla yapılmalı?", "Bakım aralığı motor tipine, model yılına ve kullanım koşuluna göre değişir; aracınızın kilometresini ve kullanımını konuşarak doğru aralığı belirliyoruz."),
          (f"{ad} için yol yardım veriyor musunuz?", f"Evet. Ankara'da {ad}'ınız yolda kaldıysa arayın; durumu değerlendirip yerinde ya da atölyede çözüm planlayalım.".replace(f"{ad}'ınız", f"{ad} aracınız")),
          (f"{ad} minibüs ve kamyonet versiyonlarına bakıyor musunuz?", "Evet. Panelvan, minibüs, kamyonet ve karavan altyapılı versiyonlara bakıyoruz."),
          (f"{ad} yetkili servisi misiniz?", "Hayır. Ducato, Boxer ve Jumper'a odaklanan bağımsız bir oto tamir atölyesiyiz.")]
    metin = f'''<h2>Ankara {E(ad)} servisi</h2><p>{E(giris)} {E(not_)}</p>
<p>{E(UC)} üzerine uzmanlaşmak, bu araçlarda sık karşılaşılan arızaları daha hızlı tanımamızı sağlıyor. Aracınızın modelini, yaklaşık model yılını, kilometresini ve şikâyetinizi anlatmanız; randevuyu ve yapılacak işlemleri doğru planlamamız için yeterli.</p>
<h2>{E(ad)} için verdiğimiz hizmetler</h2>{hz}
<h2>{E(ad)} kullanırken dikkat edilecekler</h2>
<p>Yük ve yolcu taşıyan büyük ticari araçlarda küçük belirtiler hızla büyük arızalara dönüşebilir. Gösterge panelinde yanan sarı ya da kırmızı uyarıları, çekiş kaybını, alışılmadık sesleri ve titreşimleri göz ardı etmeyin. Özellikle kırmızı uyarı, hararet ya da yağ basıncı uyarısında aracı durdurun ve bizi arayın. Bakımları zamanında yaptırmak ve motorun normlarına uygun yağ kullanmak, DPF ve turbo gibi pahalı parçaların ömrünü uzatır.</p>
<h2>{E(ad)} hakkında sık sorulanlar</h2>{sss(S_)}'''
    diger = "".join(f'<a class="ot-diger" href="/{x}/">{E(a)} Servisi →</a>' for x, a, *_ in MODELLER if x != s)
    hf, yf = MODEL_FOTO.get(s, (None, "kapak"))
    g = yol_html(yol) + hero(f"Ankara {ad} Tamir, Bakım ve Yol Yardım", giris, "Ducato · Boxer · Jumper Uzmanı", hf) \
        + iki_kolon(metin, (f'<figure class="ot-yan-foto">{resim(yf, "(max-width: 900px) 100vw, 320px")}<figcaption>Temsili görsel</figcaption></figure>' if yf in FOTO else "") + yan_listeler(haric_m=s)) \
        + f'<section class="ot-bolum ot-bolum--zemin"><div class="ot-k ot-diger-l">{diger}</div></section>' + bant(f"{ad} aracınızda sorun mu var?")
    yaz(url, f"Ankara {ad} Servisi | Tamir, Bakım, Yol Yardım",
        f"Ankara {ad} servisi: periyodik bakım, motor, debriyaj, DPF-AdBlue, fren, elektrik arızaları ve yol yardım. Ducato, Boxer ve Jumper uzmanı.",
        g, url, [yol_ld(yol, url), sss_ld(S_), {"@type": "Service", "name": f"{ad} Servisi", "serviceType": "Ticari araç tamir ve bakım", "provider": {"@id": ISL}, "areaServed": {"@type": "City", "name": "Ankara"}, "url": ALAN + url}])


# ---------------------------------------------------------------- ilçe blog yazıları
BLOG_FOTO = ["kapak", "boxer", "jumper", "boxer-bakim", "motor", "yol"]


def ilce_url(slug):
    return f"/blog/{slug}-ducato-boxer-jumper-servisi/"


def ilce_sayfa(i, d):
    slug, ad, bul, den, tip, konum, ulasim, yerler, profil, ozel = d
    url = ilce_url(slug)
    yol = [("Ana Sayfa", "/"), ("Blog", "/blog/"), (f"{ad} Ducato, Boxer, Jumper Servisi", None)]
    adr = FIRMA["adres"] or "Ankara"
    semt = (f" {ad} içinde {', '.join(yerler[:-1])} ve {yerler[-1]} gibi semtlerden gelen araçlara bakıyoruz." if len(yerler) > 2 and tip != "uzak" else "")
    tt, tm = IL.TIP_METIN[tip]
    p = lambda x: f"<p>{E(x)}</p>"
    m = []
    m.append(f"<h2>{E(bul)} Ducato, Boxer ve Jumper servisi</h2>")
    m.append(p(f"{konum}{semt}"))
    m.append(p(f"{FIRMA['ad']}, Ankara'da Fiat Ducato, Peugeot Boxer ve Citroën Jumper tamiri, bakımı ve yol yardımı yapan bağımsız bir oto tamir atölyesidir. "
               f"Bu yazıda {ad} ve çevresinde bu üç modeli kullananlar için aracın nasıl kullanıldığına göre öne çıkan arızaları, bakımda dikkat edilmesi gerekenleri, "
               f"atölyemize nasıl ulaşabileceğinizi ve yolda kalırsanız ne yapmanız gerektiğini anlatıyoruz."))
    m.append(f"<h2>{E(den)} atölyemize ulaşım</h2>")
    m.append(p(f"{ulasim} Atölye adresimiz: {adr}."))
    m.append(p("Gelmeden önce arayıp aracınızın modelini, yaklaşık model yılını, kilometresini ve şikâyetinizi anlatmanız, randevuyu ve yapılacak işlemleri doğru planlamamızı sağlar. "
               "Gösterge panelinde yanan uyarıların fotoğrafını WhatsApp'tan göndermeniz de ön değerlendirmeyi kolaylaştırır."))
    m.append(f"<h2>{E(bul)} ticari araçlar nasıl kullanılıyor?</h2>")
    m.append(p(f"{bul} Ducato, Boxer ve Jumper'lar çoğunlukla {profil} için kullanılıyor. Aracın hangi işte ve hangi yolda çalıştığı, hangi parçanın daha çabuk yıpranacağını doğrudan belirliyor."))
    m.append(p(ozel))
    hs, ha, ht = IL.ONE_CIKAN[slug]
    m.append(f"<h2>{E(bul)} öne çıkan hizmet: {E(ha)}</h2>")
    m.append(f'<p>{E(ht)} Ayrıntılar için <a href="/{hs}/">{E(dict((x[0], x[1]) for x in HIZMETLER)[hs])}</a> sayfamıza bakabilirsiniz.</p>')
    for baslik, liste, link, k in (("Fiat Ducato", IL.DUCATO, "/fiat-ducato-servisi/", 0), ("Peugeot Boxer", IL.BOXER, "/peugeot-boxer-servisi/", 1),
                                   ("Citroën Jumper", IL.JUMPER, "/citroen-jumper-servisi/", 2)):
        m.append(f"<h2>{E(bul)} {E(baslik)} servisi</h2>")
        m.append(f'<p>{E(liste[(i + k) % 3].format(B=bul))} Ayrıntılar için <a href="{link}">{E(baslik)} servisi</a> sayfamıza bakabilirsiniz.</p>')
    m.append(f"<h2>{E(tt)}</h2>")
    m.append(p(tm))
    m.append("<h2>Hangi belirtilerde aracınızı kontrol ettirmelisiniz?</h2>")
    m.append(p(f"{bul} Ducato, Boxer ya da Jumper kullanıyorsanız aşağıdaki belirtilerden birini fark ettiğinizde aracı zorlamadan kontrol ettirmenizi öneririz:"))
    m.append("<ul>" + "".join(f"<li>{E(x)}</li>" for x in IL.UYARI_LISTE) + "</ul>")
    m.append(p("Bu belirtilerin çoğu erken fark edildiğinde basit bir onarımla giderilebilir; ertelendiğinde ise turbo, enjektör, şanzıman ya da motor gibi pahalı parçalara zarar verebilir. "
               "Özellikle kırmızı uyarı, hararet ya da yağ basıncı uyarısında aracı güvenli bir yerde durdurun ve bizi arayın."))
    m.append(f"<h2>{E(ad)} için periyodik bakımda neler yapıyoruz?</h2>")
    m.append(p(IL.BAKIM_VAR[i % 3]))
    m.append('<div class="ot-tablo"><table><thead><tr><th scope="col">Kontrol</th><th scope="col">Ne zaman?</th><th scope="col">Neden önemli?</th></tr></thead><tbody>'
             '<tr><td>Motor yağı ve filtreler</td><td>Üretici bakım aralığında</td><td>Turbo, enjektör ve DPF ömrü</td></tr>'
             '<tr><td>Fren balata ve diskleri</td><td>Her bakımda</td><td>Yüklü araçta güvenli duruş</td></tr>'
             '<tr><td>Debriyaj ve volan</td><td>Belirti olduğunda</td><td>Kalkış ve vites geçişi</td></tr>'
             '<tr><td>Akü ve kızdırma sistemi</td><td>Kış öncesi</td><td>Soğukta sorunsuz çalışma</td></tr>'
             '<tr><td>Lastik ve ön düzen</td><td>Her bakımda</td><td>Yol tutuş ve yakıt tüketimi</td></tr>'
             '</tbody></table></div>')
    m.append(f"<h2>{E(ad)} için araç ömrünü uzatan öneriler</h2>")
    m.append(p(f"{bul} Ducato, Boxer ya da Jumper'ınızın daha az arıza çıkarması ve bakım masrafının düşük kalması için kullanım biçiminize uygun şu önerileri dikkate alabilirsiniz:"))
    m.append("<ol>" + "".join(f"<li>{E(x)}</li>" for x in IL.TIP_ONERI[tip]) + "</ol>")
    m.append(f"<h2>{E(bul)} yolda kalırsanız</h2>")
    m.append(p(IL.YOL_METIN[tip].format(BUL=bul)))
    m.append('<p>Yol yardım hakkında ayrıntılar için <a href="/yol-yardim/">yol yardım</a> sayfamıza bakabilirsiniz.</p>')
    m.append("<h2>Nasıl çalışıyoruz?</h2>")
    m.append(p(IL.CALISMA_VAR[(i + 1) % 3]))
    sorular = [(f"{bul} Ducato, Boxer ve Jumper servisi veriyor musunuz?",
                f"Evet. Atölyemiz İvedik OSB'de (Yenimahalle). {ad} ve çevresinden gelen Fiat Ducato, Peugeot Boxer ve Citroën Jumper araçlara periyodik bakım, tamir ve arıza tespiti yapıyor; yolda kalırsanız yol yardımı planlıyoruz."),
               (f"{den} atölyenize nasıl gelirim?", f"{ulasim} Adresimiz: {adr}."),
               ("Aracımı getirmeden önce ne yapmalıyım?", "Arayıp aracın modelini, yaklaşık yılını, kilometresini ve şikâyetinizi anlatın; gösterge panelindeki uyarıların fotoğrafını gönderin. Böylece randevuyu ve yapılacak işlemleri önceden planlayabiliriz."),
               ("Yetkili servis misiniz?", "Hayır. Ducato, Boxer ve Jumper'a odaklanan bağımsız bir oto tamir atölyesiyiz.")]
    if tip == "uzak":
        sorular.insert(2, (f"{den} aracı getirmeden önce telefonda değerlendirme yapıyor musunuz?",
                           "Evet. Belirtileri telefonda dinleyip uyarı lambalarının fotoğrafına bakıyor, aracın yola devam edip edemeyeceğini ve atölyeye getirilmesi gerekip gerekmediğini birlikte belirliyoruz."))
    m.append(f"<h2>{E(ad)} için sık sorulanlar</h2>{sss(sorular)}")
    metin = "".join(m)
    kel = IL.kelime(metin)
    baslik = f"{ad} Ducato, Boxer ve Jumper Servisi"
    giris = f"{ad} ve çevresinde Fiat Ducato, Peugeot Boxer ve Citroën Jumper kullananlar için tamir, bakım ve yol yardım rehberi. Atölyemiz İvedik OSB, Yenimahalle'de."
    foto = BLOG_FOTO[i % len(BLOG_FOTO)]
    yf = BLOG_FOTO[(i + 3) % len(BLOG_FOTO)]
    yan = f'<figure class="ot-yan-foto">{resim(yf, "(max-width: 900px) 100vw, 320px")}<figcaption>Temsili görsel</figcaption></figure>' if yf in FOTO else ""
    komsu = [x for x in IL.ILCELER if x[0] != slug][i % 20:i % 20 + 5]
    diger = '<div class="ot-kutu"><h2>Diğer ilçeler</h2><ul>' + "".join(f'<li><a href="{ilce_url(x[0])}">{E(x[1])}</a></li>' for x in komsu) + '<li><a href="/blog/">Tüm ilçeler</a></li></ul></div>'
    g = yol_html(yol) + hero(baslik, giris, "Ankara · İlçe rehberi", foto) + iki_kolon(metin, yan + diger + yan_listeler()) + bant(f"{ad} için Ducato, Boxer ya da Jumper servisi mi arıyorsunuz?")
    desc = f"{ad} Ducato, Boxer ve Jumper servisi: {profil.split(',')[0]} yapan ticari araçlar için tamir, bakım, DPF-AdBlue, debriyaj, fren ve yol yardım. İvedik OSB atölyesi."
    if len(desc) > 165:
        desc = f"{ad} Ducato, Boxer ve Jumper servisi: tamir, periyodik bakım, DPF-AdBlue, debriyaj, fren ve yol yardım. Atölye İvedik OSB, Yenimahalle."
    makale = {"@type": "BlogPosting", "@id": ALAN + url + "#yazi", "headline": baslik, "description": desc, "inLanguage": "tr",
              "datePublished": GUNCEL, "dateModified": GUNCEL, "wordCount": kel, "mainEntityOfPage": {"@id": ALAN + url + "#sayfa"},
              "author": {"@type": "Organization", "@id": ISL, "name": FIRMA["ad"]}, "publisher": {"@id": ISL},
              "about": [{"@type": "Place", "name": f"{ad}, Ankara"}, {"@type": "Service", "name": "Ticari araç tamir ve bakım"}]}
    if foto in FOTO:
        makale["image"] = f"{ALAN}/img/{foto}-1400.webp"
    yaz(url, f"{ad} Ducato, Boxer, Jumper Servisi | {FIRMA['ad']}", desc, g, "/blog/", [yol_ld(yol, url), makale, sss_ld(sorular)])
    return kel


def blog_sayfa():
    yol = [("Ana Sayfa", "/"), ("Blog", None)]
    gruplar = [("Merkez ilçeler", ("sehir", "sanayi")), ("Çevre ilçeler", ("cevre",)), ("Merkeze uzak ilçeler", ("uzak",))]
    k = ""
    for b, tipler in gruplar:
        k += f"<h2>{E(b)}</h2><ul>" + "".join(f'<li><a href="{ilce_url(d[0])}">{E(d[1])} Ducato, Boxer ve Jumper Servisi</a></li>'
                                              for d in IL.ILCELER if d[4] in tipler) + "</ul>"
    m = (f"<p>{FIRMA['ad']}, Ankara'da Fiat Ducato, Peugeot Boxer ve Citroën Jumper tamiri, bakımı ve yol yardımı yapan bağımsız bir oto tamir atölyesidir. "
         "Ankara'nın 25 ilçesi için hazırladığımız yazılarda her ilçede bu araçların nasıl kullanıldığını, öne çıkan arızaları, bakım önerilerini ve atölyemize ulaşımı anlatıyoruz.</p>" + k)
    g = yol_html(yol) + hero("Ankara İlçelerinde Ducato, Boxer ve Jumper Servisi", "Ankara'nın 25 ilçesi için tamir, bakım ve yol yardım rehberi.", "Blog", "boxer") \
        + f'<section class="ot-bolum"><div class="ot-k ot-metin ot-metin--orta">{m}</div></section>' + bant()
    yaz("/blog/", f"Ankara İlçelerinde Ducato, Boxer, Jumper Servisi | {FIRMA['ad']}",
        "Ankara'nın 25 ilçesi için Fiat Ducato, Peugeot Boxer ve Citroën Jumper tamir, bakım ve yol yardım rehberi. Atölye İvedik OSB, Yenimahalle.",
        g, "/blog/", [yol_ld(yol, "/blog/"), {"@type": "CollectionPage", "@id": ALAN + "/blog/#liste", "name": "Ankara ilçe rehberi"}])


def hakkimizda():
    yol = [("Ana Sayfa", "/"), ("Hakkımızda", None)]
    m = f'''<h2>{E(FIRMA["ad"])}</h2>
<p>{E(FIRMA["ad"])}, Ankara'da Fiat Ducato, Peugeot Boxer ve Citroën Jumper için tamir, bakım ve yol yardım hizmeti veren bağımsız bir oto tamir atölyesidir. Fiat, Peugeot ve Citroën'in yetkili servisi değiliz; bu üç modele odaklanmayı seçtik.</p>
<h2>Neden bu üç model?</h2><p>{E(ORTAK[0][1])}</p>
<h2>Nasıl çalışıyoruz?</h2><p>Aracınızın durumunu dinliyor, kontrol ve arıza tespitinden sonra yapılacak işlemleri ve maliyeti onarıma başlamadan önce sizinle konuşuyoruz. Onayınızla onarımı yapıyor, yapılan işlemleri anlatarak aracınızı teslim ediyoruz.</p>'''
    g = yol_html(yol) + hero("Hakkımızda", "Ankara'da Ducato, Boxer ve Jumper'a odaklanan bağımsız oto tamir atölyesi.", "", "kapak") + f'<section class="ot-bolum"><div class="ot-k ot-metin ot-metin--orta">{m}</div></section>' + bant()
    yaz("/hakkimizda/", "Hakkımızda | Ankara Oto Tamircisi", "Ankara'da Fiat Ducato, Peugeot Boxer ve Citroën Jumper'a odaklanan bağımsız oto tamir atölyesi.", g, "/hakkimizda/", [yol_ld(yol, "/hakkimizda/")])


def iletisim():
    yol = [("Ana Sayfa", "/"), ("İletişim", None)]
    kutular = ""
    if TEL:
        kutular += f'<a href="tel:{TEL}">{I_TEL}<span><small>Telefon</small><b>{TELG}</b></span></a>'
    if WA:
        kutular += f'<a class="ot-il-wa" href="{WA}" target="_blank" rel="noopener">{I_WA}<span><small>WhatsApp</small><b>Mesaj gönder</b></span></a>'
    if not kutular:
        kutular = '<p class="ot-not">Telefon ve WhatsApp bilgileri yakında eklenecek.</p>'
    adr = (f"<h2>Adres</h2><p>{E(FIRMA['adres'])}</p>"
           f'<p><a href="https://www.google.com/maps/search/?api=1&amp;query={quote(FIRMA["adres"])}" target="_blank" rel="noopener">Haritada aç →</a></p>') if FIRMA["adres"] else ""
    m = f'''<div class="ot-il">{kutular}</div>{adr}
<h2>Ararken hazır tutun</h2><ul class="ot-liste"><li>Aracın modeli (Ducato, Boxer, Jumper) ve yaklaşık model yılı</li><li>Kilometre</li><li>Şikâyetiniz ve ne zaman başladığı</li><li>Gösterge panelindeki uyarıların fotoğrafı</li></ul>'''
    g = yol_html(yol) + hero("İletişim", "Ducato, Boxer ve Jumper'ınız için arayın ya da yazın.", "", "jumper") + f'<section class="ot-bolum"><div class="ot-k ot-metin ot-metin--orta">{m}</div></section>'
    yaz("/iletisim/", "İletişim | Ankara Oto Tamircisi", "Ankara Oto Tamircisi iletişim: Fiat Ducato, Peugeot Boxer ve Citroën Jumper tamir, bakım ve yol yardım.", g, "/iletisim/", [yol_ld(yol, "/iletisim/")])


def main():
    for p in KOK.iterdir():
        if p.name in KORU or p.name == "img":
            continue
        shutil.rmtree(p) if p.is_dir() else p.unlink()
    gorseller()
    for f in ("ot.css", "ot.js"):
        shutil.copy(KAYNAK / f, KOK / f)
    shutil.copytree(KAYNAK / "fonts", KOK / "fonts", dirs_exist_ok=True)
    ana(); hizmetler_sayfa()
    for m in MODELLER:
        model(*m)
    for h in HIZMETLER:
        hizmet(*h)
    hakkimizda(); iletisim()
    blog_sayfa()
    ILCE_KELIME.extend(ilce_sayfa(i, d) for i, d in enumerate(IL.ILCELER))
    yaz("/404.html", "Sayfa bulunamadı | Ankara Oto Tamircisi", "Sayfa bulunamadı.", hero("Sayfa bulunamadı", "Aradığınız sayfa yok ya da taşınmış.") + hizmet_kartlari(), noindex=True)
    if TASLAK:
        (KOK / "robots.txt").write_text("User-agent: *\nDisallow: /\n", encoding="utf-8")
    else:
        botlar = ["Googlebot", "Bingbot", "OAI-SearchBot", "ChatGPT-User", "Claude-SearchBot", "Claude-User", "PerplexityBot", "Perplexity-User"]
        (KOK / "robots.txt").write_text("".join(f"User-agent: {b}\nAllow: /\n\n" for b in botlar)
                                        + f"User-agent: *\nAllow: /\n\nSitemap: {ALAN}/sitemap.xml\n", encoding="utf-8")
        (KOK / "llms.txt").write_text(llms(), encoding="utf-8")
        (KOK / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                         + "".join(f"<url><loc>{ALAN}{u}</loc></url>" for u in SAYFA) + "</urlset>", encoding="utf-8")
    (KOK / ".nojekyll").write_text("", encoding="utf-8")
    (KOK / "CNAME").write_text(ALAN.split("//", 1)[1] + "\n", encoding="utf-8")
    (KOK / "google385f2547743e4279.html").write_text("google-site-verification: google385f2547743e4279.html", encoding="utf-8")  # GSC 2026-12-15
    print(len(SAYFA), "sayfa", "(TASLAK/noindex)" if TASLAK else "", "| ilçe kelime min/maks:", min(ILCE_KELIME), max(ILCE_KELIME))


def llms():
    t = [f"# {FIRMA['ad']}", "", f"> {FIRMA['ad']}, Ankara'da Fiat Ducato, Peugeot Boxer ve Citroën Jumper tamiri, bakımı ve yol yardımı yapan bağımsız bir oto tamir atölyesidir. Yetkili servis değildir."]
    if TEL:
        t += ["", f"Telefon: {TELG}"]
    if FIRMA["adres"]:
        t += [f"Adres: {FIRMA['adres']}"]
    t += ["", "## Modeller"] + [f"- [{a} Servisi]({ALAN}/{s}/): {a} tamir, bakım ve yol yardım" for s, a, *_ in MODELLER]
    t += ["", "## Hizmetler"] + [f"- [{a}]({ALAN}/{s}/): {k}" for s, a, i, k in HIZMETLER]
    t += ["", "## Ankara ilçeleri"] + [f"- [{d[1]} Ducato, Boxer ve Jumper Servisi]({ALAN}{ilce_url(d[0])})" for d in IL.ILCELER]
    t += ["", "## Kurumsal", f"- [Hakkımızda]({ALAN}/hakkimizda/)", f"- [İletişim]({ALAN}/iletisim/)", ""]
    return "\n".join(t)


if __name__ == "__main__":
    main()
