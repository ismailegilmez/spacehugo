"""Builds the Spacehugo Pets website into ../docs.

One product (The Hugo Carrier) in nine colours. Edit products.py for copy and colours,
config.json for links, site.css for the look, then run:  python3 build.py
Photos are read from ~/dev/spacehugo/photos/carrier-v3/<stem>.png and resized into docs/img/carrier.
The KVKK text is hand-kept inside docs/kvkk.html's <article>; the build keeps that text and renews the page around it.
"""
import json, html, shutil
from datetime import date
from pathlib import Path
from PIL import Image, ImageChops
from products import CARRIER, COLORS, BUILD, DETAILS

SRC = Path(__file__).parent
DIST = SRC.parent / "docs"
PHOTOS = Path.home() / "dev/spacehugo/photos/carrier-v3"
PHOTOS_V4 = Path.home() / "dev/spacehugo/photos/carrier-v4"   # text-only logo, belt loops, plate (2026-12-27); wins over v3
CFG = json.loads((SRC / "config.json").read_text())
BASE = CFG["base_url"].rstrip("/")
e = html.escape
YEAR = date.today().year + (1 if date.today().month == 12 else 0)


# ---------- images ----------
IVORY = (243, 238, 228)


def photo(stem, sub="", tint=True):
    """Resizes a carrier photo into docs/img/carrier and returns its web path without extension.
    Studio shots are multiplied by the page's ivory so their white background becomes the page itself."""
    src = PHOTOS_V4 / f"{stem}.png"
    if not src.exists():
        src = PHOTOS / sub / f"{stem}.png"
    if not src.exists():
        return None
    out = DIST / "img/carrier"
    out.mkdir(parents=True, exist_ok=True)
    name = stem.split("_", 1)[0] if stem[:2].isdigit() else stem
    for w, suffix in ((1400, ""), (720, "-s")):
        dst = out / f"{name}{suffix}.jpg"
        if not dst.exists() or dst.stat().st_mtime < src.stat().st_mtime:
            im = Image.open(src).convert("RGB")
            if im.width > w:
                im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
            if tint:
                im = ImageChops.multiply(im, Image.new("RGB", im.size, IVORY))
            im.save(dst, quality=84, optimize=True, progressive=True)
    return f"img/carrier/{name}"


def img(path, alt, sizes="100vw", lazy=True, cls=""):
    if not path:
        return ""
    w, h = Image.open(DIST / f"{path}.jpg").size
    c = f' class="{cls}"' if cls else ""
    ld = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    return (f'<img{c} src="{path}.jpg" srcset="{path}-s.jpg 720w, {path}.jpg {w}w" sizes="{sizes}" '
            f'width="{w}" height="{h}" alt="{e(alt)}"{ld}>')


ARROW = ('<svg class="out" viewBox="0 0 12 12" width="11" height="11" aria-hidden="true">'
         '<path d="M3.5 2.5h6v6M9.5 2.5l-7 7" fill="none" stroke="currentColor" stroke-width="1.2"/></svg>')


def ext(url, label, cls="", arrow=True):
    c = f' class="{cls}"' if cls else ""
    return (f'<a{c} href="{e(url)}" target="_blank" rel="noopener">{label}{ARROW if arrow else ""}'
            '<span class="sr"> (yeni sekmede açılır)</span></a>')


# ---------- shared parts ----------
def head(title, desc, path):
    canon = BASE + "/" + ("" if path == "index.html" else path)
    return f"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="claude:search" content="Spacehugo Pets web sitesi: tek ürün, The Hugo Carrier köpek taşıma çantası; dokuz renk, yapı, gizli AirTag gözü, kutudaki üç hediye, ölçüler ve sorular. Fildişi zemin, zümrüt yeşili ve ince altın çizgilerle sakin lüks bir marka sayfası.">
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{e(canon)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Spacehugo">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{e(canon)}">
<meta property="og:image" content="{BASE}/img/og.jpg">
<meta property="og:locale" content="tr_TR">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#F3EEE4">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="artifact-thumbnail" href="img/og.jpg">
<link rel="preload" href="fonts/cormorant-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/jost-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="site.css">
</head>
<body>
<a class="skip" href="#main">İçeriğe geç</a>
"""


NAV = [("index.html#canta", "Çanta"), ("index.html#renkler", "Renkler"), ("index.html#hediyeler", "Hediyeler"), ("hikayemiz.html", "Hikâyemiz")]


def header(cur=""):
    nav = "".join(f'<a href="{h}"{" aria-current=page" if h == cur else ""}>{t}</a>' for h, t in NAV)
    panel = "".join(f'<a href="{h}">{t}</a>' for h, t in NAV + [("index.html#sss", "Sorular"), ("iletisim.html", "İletişim")])
    return f"""<header class="top"><div class="bar">
<details class="menu"><summary aria-label="Menü"><span></span></summary><nav class="panel" aria-label="Mobil menü">{panel}</nav></details>
<nav class="main-nav" aria-label="Ana menü">{nav}</nav>
<a class="brand" href="index.html" aria-label="Spacehugo ana sayfa"><img src="img/spacehugo-wordmark-charcoal.svg" alt="spacehugo" width="150" height="25"></a>
<div class="tools"><a class="hide-m" href="iletisim.html">İletişim</a>{ext(CFG['instagram'], "Takip et", "btn sm", arrow=False)}</div>
</div></header>
<main id="main">
"""


def footer():
    return f"""</main>
<footer><div class="wrap">
<div class="foot">
<div class="about"><img src="img/spacehugo-wordmark-charcoal.svg" alt="spacehugo" width="150" height="25">
<p>Dostlarıyla her yere birlikte gidenler için, az ve iyi yapılmış şeyler.</p></div>
<div><h2>Spacehugo</h2><ul><li><a href="index.html#canta">The Hugo Carrier</a></li><li><a href="index.html#renkler">Renkler</a></li><li><a href="index.html#hediyeler">Hediyeler</a></li><li><a href="hikayemiz.html">Hikâyemiz</a></li></ul></div>
<div><h2>Yardım</h2><ul><li><a href="index.html#sss">Sorular</a></li><li><a href="iletisim.html">İletişim</a></li><li><a href="kvkk.html">KVKK aydınlatma metni</a></li><li><a href="cerez.html">Çerez politikası</a></li></ul></div>
<div><h2>Takip et</h2><ul><li>{ext(CFG['instagram'], "Instagram")}</li><li>{ext(CFG['facebook'], "Facebook")}</li></ul></div>
</div>
<div class="legal"><span>© {YEAR} Spacehugo</span><span>AirTag, Apple Inc.'in tescilli markasıdır. Spacehugo'nun Apple ile bir bağlantısı yoktur; AirTag çantayla birlikte verilmez.</span></div>
</div></footer>
</body>
</html>
"""


def write(name, body):
    (DIST / name).write_text(body)


# ---------- home ----------
def colour_picker():
    inputs, figs, labels, css = [], [], [], []
    for i, (slug, name, surf, stem, hexc) in enumerate(COLORS):
        p = photo(stem)
        chk = " checked" if i == 0 else ""
        inputs.append(f'<input class="sr" type="radio" name="renk" id="c-{slug}" value="{slug}"{chk}>')
        alt = f"{CARRIER['name']}, {name}: {surf.lower()}"
        figs.append(f'<figure class="im-{slug}">{img(p, alt, "(max-width:900px) 100vw, 60vw", lazy=i > 0)}</figure>')
        labels.append(f'<label for="c-{slug}" style="--sw:{hexc}"><i aria-hidden="true"></i><b>{e(name)}</b><span>{e(surf)}</span></label>')
        css.append(f"#c-{slug}:checked~.stage .im-{slug}{{opacity:1;filter:none;z-index:1}}"
                   f"#c-{slug}:checked~.pick label[for=c-{slug}]{{--on:1}}"
                   f"#c-{slug}:focus-visible~.pick label[for=c-{slug}] i{{outline:2px solid var(--ink);outline-offset:4px}}")
    return f"""<section class="ledger" id="renkler" aria-labelledby="renk-h">
<style>{"".join(css)}</style>
{"".join(inputs)}
<div class="stage">{"".join(figs)}</div>
<div class="pick">
<h2 id="renk-h">Dokuz renk</h2>
<p>Dış yüz mikrofiber vegan deri ya da süet görünümlü mikrofiber. Gerçek deri hiçbir zaman kullanılmaz. İçi her renkte kapitone, aksesuarı altın tonlu.</p>
<div class="chips" role="group" aria-label="Renk seç">{"".join(labels)}</div>
</div>
</section>
"""


LIFESTYLE = [
    ("32_yasam_sehir_sivava", "Şehirde elinde The Hugo Carrier taşıyan kadın; içinde bir şivava"),
    ("33_yasam_kafe_poodle", "Kafede, sandalyede duran çantadan bakan toy poodle"),
    ("34_yasam_jet_pomeranian", "Özel jete yürürken omuz askısıyla taşınan çanta; içinde bir pomeranian"),
    ("35_yasam_otel_yorkie", "Otel lobisinde kapısı açık çantadan çıkan yorkshire terrier"),
    ("36_yasam_marina_poodle", "Marinada elde taşınan çanta; içinde bir toy poodle"),
    ("37_yasam_kis_sivava", "Karlı alışveriş caddesinde çanta; içinde kazaklı bir şivava"),
]


def home():
    hero = photo(COLORS[0][3])
    shutil.copy(DIST / f"{hero}.jpg", DIST / "img/og.jpg")
    builds = "".join(f'<figure class="b{i}">{img(photo(s), t, "(max-width:900px) 100vw, 40vw")}<figcaption><h3>{e(t)}</h3><p>{e(d)}</p></figcaption></figure>'
                     for i, (s, t, d) in enumerate(BUILD))
    details = "".join(f'<figure>{img(photo(s), t, "(max-width:700px) 50vw, 25vw")}<figcaption><b>{e(t)}</b><span>{e(d)}</span></figcaption></figure>' for s, t, d in DETAILS)
    gifts_img = photo("gifts_set", "gifts") or photo("14_zumrut_yesili_cikarilabilir_yatak_tekil")
    collar_img = photo("gifts_collar", "gifts")
    bed_img = photo("14_zumrut_yesili_cikarilabilir_yatak_tekil")
    pocket = photo("15_zumrut_yesili_makro_ic_mekan_karabina", tint=False)
    life = photo("20_zumrut_yesili_yasam_tarzi_kafe_otel", tint=False)
    car = photo("31_araba_emniyet_kemeri", tint=False)
    card = photo("29_orijinallik_karti")
    lifes = "".join(f'<figure>{img(photo(st, tint=False), a, "(max-width:700px) 100vw, 33vw")}</figure>' for st, a in LIFESTYLE)
    faq = [
        ("Ne zaman satışa çıkacak?", "Yakında. Çıkış tarihini ve nereden alınacağını ilk Instagram'da duyuracağız."),
        ("Uçakta kabine alınır mı?", "Havayoluna göre değişir. Pegasus'un kabin sınırı 50 × 32 × 32 cm; The Hugo Carrier bu ölçüye uyar. "
         "THY'nin sınırı 40 × 30 × 23 cm; bu çanta THY kabinine uygun değildir. Havayollarında köpek ve çanta birlikte en fazla 8 kg olabilir. "
         "Uçuştan önce havayolunla teyit et."),
        ("Hangi büyüklükte köpek için?", "Küçük ırklar için. Azami köpek ağırlığını ilk üretimdeki yük testinden sonra burada yazacağız."),
        ("Gerçek deri var mı?", "Hayır. Dış yüz mikrofiber vegan deri ya da süet görünümlü mikrofiber; Spacehugo gerçek deri kullanmaz."),
        ("Hediyeler her çantada var mı?", "Evet. Her çantayla kapitone yatak, iki renkli tasma (dışı çantanın, içi astarın renginde), AirTag tutucu ve pasaport ile aşı karnesi kılıfı gelir. Tasmanın boyunu siparişte seçersin."),
        ("Çantanın orijinal olduğunu nasıl anlarım?", "Her çanta numaralıdır. İç astardaki metal plakadaki numara, çantayla gelen orijinallik kartındaki numarayla aynıdır."),
        ("Arabada nasıl taşınır?", "Arka yüzdeki iki deri ilmekten arabanın emniyet kemerini geçir ve tak; çanta koltukta sabit durur."),
        ("AirTag çantayla geliyor mu?", "Hayır. Çantanın içinde onun için gizli bir göz, hediye olarak da tasmaya takılan bir tutucu var; AirTag'i sen koyarsın."),
        ("Nasıl temizlenir?", "Dış yüzü nemli, yumuşak bir bezle sil. Süet görünümlü renklerde yumuşak bir süet fırçası kullan. Yatak çantadan çıkar."),
    ]
    faq_html = "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in faq)
    specs = [("Dış ölçü", CARRIER["size"]), ("İç ölçü", "yaklaşık 48 × 28 × 28 cm"), ("Dış yüz", "Mikrofiber vegan deri ya da süet görünümlü mikrofiber"),
             ("İç", "Kapitone astar, fermuarlı iç cep, gizli AirTag gözü, numaralı metal plaka"),
             ("Açılış", "Sol yanda aşağı inen kapı, üstte rulo olan file")
             , ("Dış", "Arkada iki fermuarlı cep, valiz bandı, emniyet kemeri ilmekleri; tabanda beş metal ayak"), ("Pakette", "Çanta, kapitone yatak, tasma, AirTag tutucu, pasaport ve aşı karnesi kılıfı, orijinallik kartı, toz torbası")]
    spec_html = "".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in specs)
    ld = {"@context": "https://schema.org", "@type": "Product", "name": CARRIER["name"], "brand": {"@type": "Brand", "name": "Spacehugo"},
          "description": CARRIER["meta"], "image": f"{BASE}/{hero}.jpg", "color": ", ".join(c[1] for c in COLORS),
          "material": "Mikrofiber vegan deri"}

    b = head("The Hugo Carrier · Spacehugo", CARRIER["meta"], "index.html")
    b += header()
    b += f"""<section class="hero">
<div class="hero-copy">
<h1>The Hugo Carrier</h1>
<p class="line">Dostun için sakin, sağlam ve kusursuz bir oda.</p>
<p>Altı yüzü sert, kenarları kesintisiz. Üstten açılan file, aşağı inen tek kapı, içinde gizli bir AirTag gözü. Yanında dört hediyeyle.</p>
<p class="price"><span>Yakında</span></p>
<div class="ctas">{ext(CFG['instagram'], "Çıkışı takip et", "btn")}<a class="link" href="#renkler">Dokuz rengi gör</a></div>
</div>
<figure class="hero-img">{img(hero, f"{CARRIER['name']}, zümrüt yeşili; sol yandaki kapı aşağı inmiş, içinde kapitone yatak", "(max-width:900px) 100vw, 58vw", lazy=False)}</figure>
</section>

<section class="say"><p>Önce tek bir çanta. Ölçüsü, malzemesi ve her fermuarının yeri tek tek düşünüldü.</p></section>

{colour_picker()}

<section class="build" id="canta" aria-labelledby="canta-h">
<div class="wrap">
<h2 id="canta-h">Kenarlar sert.<br>Fermuarlar içeride.</h2>
<div class="build-grid">{builds}</div>
</div>
</section>

<section class="secret" aria-labelledby="gizli-h">
<div class="wrap secret-in">
<figure>{img(pocket, "Çantanın içi: kapitone astar, fermuarlı gizli cep ve numaralı altın plaka", "(max-width:900px) 100vw, 50vw")}</figure>
<div>
<h2 id="gizli-h">İçinde gizli bir göz.</h2>
<p>Arka astarın alt köşesinde, yatağın arkasında kalan fermuarlı küçük bir göz. İçine bir AirTag koy; çanta bir yerde kalırsa nerede olduğunu telefonundan görürsün.</p>
<p>Göz dışarıdan görünmez. Çantayı alan, içinde bir şey olduğunu bilmez.</p>
<p class="fine">AirTag çantayla birlikte verilmez.</p>
</div>
</div>
</section>

<section class="gifts" id="hediyeler" aria-labelledby="hediye-h">
<div class="wrap">
<h2 id="hediye-h">Çantayla dört hediye.</h2>
<div class="gift-grid">
<figure class="g-main">{img(gifts_img, "Hediye seti: kapitone yatak, zümrüt yeşili tasma, AirTag tutucu ve pasaport kılıfı", "(max-width:900px) 100vw, 55vw")}</figure>
<ul class="gift-list">
<li><h3>Kapitone yatak</h3><p>Çantanın içinde, dostunun ölçüsünde. Çıkarılır; evde de onun yeri olur. 46 × 26 × 5 cm.</p></li>
<li><h3>İki renkli tasma</h3><p>Dışı çantanın renginde, boynuna gelen içi astarın renginde; altın tokalı. Boyunu siparişte seçersin.</p></li>
<li><h3>AirTag tutucu</h3><p>Aynı deriden; tasmaya takılır, AirTag'i yuvasında saklar. Dışarıda da dostunun yerini bilirsin.</p></li>
<li><h3>Pasaport ve aşı karnesi kılıfı</h3><p>Aynı deriden, iki cepli. Yolculukta onun aşı karnesi, senin pasaportun bir arada.</p></li>
</ul>
{f'<figure class="g-side">{img(collar_img, "Zümrüt yeşili tasma ve ona takılı AirTag tutucu", "(max-width:900px) 100vw, 30vw")}</figure>' if collar_img else f'<figure class="g-side">{img(bed_img, "Çantadan çıkarılmış kapitone yatak", "(max-width:900px) 100vw, 30vw")}</figure>'}
</div>
</div>
</section>

<section class="details" aria-labelledby="detay-h">
<div class="wrap">
<h2 id="detay-h">Yolda düşünülmüş ayrıntılar.</h2>
<div class="detail-grid">{details}</div>
</div>
</section>


<section class="road" aria-labelledby="yol-h">
<div class="wrap road-in">
<figure>{img(car, "Arabanın arka koltuğunda The Hugo Carrier; emniyet kemeri arka yüzdeki ilmeklerden geçmiş", "(max-width:900px) 100vw, 58vw")}</figure>
<div><h2 id="yol-h">Arabada, kemerli.</h2>
<p>Arka yüzde iki deri ilmek var. Arabanın emniyet kemeri ikisinin içinden geçer ve takılır; çanta koltukta kaymadan durur.</p></div>
</div>
</section>

<section class="numbered" aria-labelledby="no-h">
<div class="wrap road-in flip">
<figure>{img(card, "Orijinallik kartı ve numaralı metal plaka: spacehugo, No. 0001", "(max-width:900px) 100vw, 50vw")}</figure>
<div><h2 id="no-h">Her çanta numaralı.</h2>
<p>İç astarda, altın tonlu küçük bir metal plaka. Üzerinde çantanın numarası yazılı; aynı numara çantayla gelen orijinallik kartında.</p></div>
</div>
</section>

<figure class="life">{img(life, "Bir otelin kafesinde mermer masada The Hugo Carrier, kapısı açık", "100vw")}<figcaption>Kafede, otelde, yolda.</figcaption></figure>
<section class="lifes" aria-label="Hayatın içinde"><div class="wrap lifes-grid">{lifes}</div></section>

<section class="facts" aria-labelledby="olcu-h">
<div class="wrap facts-in">
<div><h2 id="olcu-h">Ölçüler</h2><dl class="specs">{spec_html}</dl></div>
<div id="sss"><h2>Sorular</h2><div class="faq">{faq_html}</div></div>
</div>
</section>

<section class="close">
<img src="img/hugo-seal.svg" alt="Hugo, Spacehugo'nun mührü" width="96" height="96">
<p>The Hugo Carrier yakında.</p>
{ext(CFG['instagram'], "Instagram'da takip et", "btn")}
</section>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
"""
    b += footer()
    write("index.html", b)


# ---------- text pages ----------
def text_page(name, title, desc, inner):
    write(name, head(f"{title} · Spacehugo", desc, name) + header(name) + f'<article class="page">{inner}</article>\n' + footer())


def pages():
    story = photo("17_zumrut_yesili_makro_ust_donanim", tint=False)
    text_page("hikayemiz.html", "Hikâyemiz", "Spacehugo, dostlarıyla her yere birlikte gidenler için köpek taşıma çantası yapar.", f"""
<h1>Dostun yanında, her yerde.</h1>
<p class="lead">Spacehugo, dostlarıyla her yere birlikte gidenler için kuruldu.</p>
<figure>{img(story, "The Hugo Carrier'ın üst yüzü: rulo olmuş file ve altın tonlu donanım", "(max-width:760px) 100vw, 760px")}</figure>
<p>Bir köpekle yolculuk; bir kafe masası, bir otel lobisi, bir uçak koltuğunun altı demek. Biz bu anlar için önce tek bir çanta yaptık ve her ayrıntısını tek tek düşündük: kenarları sert, fermuarları içeride, kapısı yere iniyor, içinde gizli bir göz var.</p>
<p>Az şey yapıyoruz. Gerçek deri kullanmıyoruz. Her renk kendi adıyla, her ölçü açıkça yazılı.</p>
<div class="hugo"><img src="img/hugo-seal.svg" alt="Hugo, Spacehugo'nun kıvırcık tüylü mührü" width="140" height="140">
<div><h2>Hugo</h2><p>Mührümüzdeki kıvırcık dost Hugo, her çantamızın küçük imzası; ilk çantamız da onun adını taşıyor.</p></div></div>
<p>Soruların ve önerilerin için <a href="iletisim.html">bize yaz</a>.</p>""")

    text_page("iletisim.html", "İletişim", "Spacehugo ile iletişim: Instagram, e-posta ve Facebook.", f"""
<h1>Buradayız.</h1>
<p class="lead">The Hugo Carrier ile ilgili her sorunu yanıtlamaktan mutluluk duyarız.</p>
<div class="contact">
<a href="{e(CFG['instagram'])}" target="_blank" rel="noopener"><b>Instagram</b><span>{e(CFG['instagram_handle'])} hesabına mesaj gönder.</span></a>
<div><b>E-posta</b><span>{e(CFG['email'])}</span></div>
<a href="{e(CFG['facebook'])}" target="_blank" rel="noopener"><b>Facebook</b><span>Spacehugo sayfasını takip et.</span></a>
</div>""")

    k = (DIST / "kvkk.html").read_text()      # hand-kept legal text: keep the article, renew the page around it
    k = k[k.index(">", k.index("<article")) + 1:k.rindex("</article>")]
    text_page("kvkk.html", "KVKK aydınlatma metni", "Spacehugo kişisel verilerin korunması aydınlatma metni.", k)

    text_page("cerez.html", "Çerez politikası", "Spacehugo web sitesi çerez politikası.", """
<h1>Çerez politikası</h1>
<p class="lead">Bu web sitesi çerez kullanmaz.</p>
<p>Sitemizde reklam, analiz veya takip amaçlı çerez, piksel ya da benzeri bir teknoloji bulunmaz. Yazı tipleri ve görseller kendi sunucumuzdan yüklenir; ziyaretin üçüncü taraf hizmetlere aktarılmaz.</p>
<p>Instagram veya Facebook bağlantılarına tıkladığında ilgili sitelere geçersin; bu sitelerin kendi çerez politikaları geçerlidir.</p>
<p>İleride ölçüm veya reklam amaçlı çerez kullanmaya başlarsak bu politikayı güncelleyecek ve önceden onayını alacağız.</p>""")

    write("404.html", head("Sayfa bulunamadı · Spacehugo", "Aradığın sayfa bulunamadı.", "404.html") + header()
          + '<article class="page center"><h1>Bu sayfa burada değil.</h1><p class="lead">Aradığın sayfa taşınmış ya da kaldırılmış olabilir.</p><a class="btn" href="index.html">Ana sayfaya dön</a></article>\n' + footer())


OLD = ["pets.html", "urun-atlas.html", "urun-luna-lux.html", "urun-luna.html", "urun-lyra.html", "urun-nova.html",
       "urun-orbit-lux.html", "urun-orbit.html", "urun-sirius.html", "urun-vega.html"]


def statics():
    """Old baby-bag addresses now forward to the home page; old images and video are removed."""
    for name in OLD:
        write(name, f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="robots" content="noindex">'
                    f'<meta http-equiv="refresh" content="0; url=index.html"><link rel="canonical" href="{BASE}/"><title>Spacehugo</title></head>'
                    '<body><p><a href="index.html">Spacehugo ana sayfa</a></p></body></html>\n')
    for d in ["atlas", "luna", "luna-lux", "lyra", "nova", "orbit", "orbit-lux", "sirius", "vega"]:
        shutil.rmtree(DIST / "img" / d, ignore_errors=True)
    shutil.rmtree(DIST / "video", ignore_errors=True)
    shutil.copy(SRC / "site.css", DIST / "site.css")
    urls = ["", "hikayemiz.html", "iletisim.html", "kvkk.html", "cerez.html"]
    (DIST / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                      + "".join(f"<url><loc>{BASE}/{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    (DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")


if __name__ == "__main__":
    home()
    pages()
    statics()
    print("ok")
