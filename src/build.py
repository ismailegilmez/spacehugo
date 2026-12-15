"""Builds the Spacehugo website into ../dist.

Edit config.json for links and company details, products.py for product copy,
then run:  python3 build.py
Photos are read from ~/dev/spacehugo/photos/<product>/<shot>.png and resized into dist/img.
"""
import json, shutil, html, sys
from datetime import date
from pathlib import Path
from PIL import Image
from products import PRODUCTS, PETS, COLORS

SRC = Path(__file__).parent
DIST = SRC.parent / "docs"
PHOTOS = Path.home() / "dev/spacehugo/photos"
BRAND = Path.home() / "dev/spacehugo/brand-system/up"
CFG = json.loads((SRC / "config.json").read_text())
e = html.escape
warnings = []


# ---------- images ----------
def photo(pid, shot):
    """Returns the web path of a product photo, or None when it has not been shot yet."""
    src = PHOTOS / pid / f"{shot}.png"
    if not src.exists():
        return None
    out = DIST / "img" / pid
    out.mkdir(parents=True, exist_ok=True)
    for w, suffix in ((1120, ""), (600, "-s")):
        dst = out / f"{shot}{suffix}.jpg"
        if not dst.exists() or dst.stat().st_mtime < src.stat().st_mtime:
            im = Image.open(src).convert("RGB")
            im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
            im.save(dst, quality=82, optimize=True, progressive=True)
    return f"img/{pid}/{shot}"


def img(path, alt, sizes="100vw", lazy=True, cls=""):
    if not path:
        return ""
    c = f' class="{cls}"' if cls else ""
    ld = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    return (f'<img{c} src="{path}.jpg" srcset="{path}-s.jpg 600w, {path}.jpg 1120w" sizes="{sizes}" '
            f'width="1120" height="1400" alt="{e(alt)}"{ld}>')


def first(pid, *shots):
    for s in shots:
        p = photo(pid, s)
        if p:
            return p, s
    return None, None


def compare(pid, name):
    """Before/after slider: the same open bag full and empty (shots c5-full / c5-empty)."""
    full, empty = photo(pid, "c5-full"), photo(pid, "c5-empty")
    if not (full and empty):
        return ""
    sz = "(max-width:900px) 92vw, 46vw"
    return (f'<div class="ba" style="--pos:50%">{img(empty, name + " boş, bütün gözleri görünüyor", sz)}'
            f'<div class="ba-top">{img(full, name + " dolu, her şey kendi gözünde", sz)}</div>'
            '<span class="ba-tag l">Dolu</span><span class="ba-tag r">Boş</span><span class="ba-line" aria-hidden="true"><span class="ba-knob"><svg viewBox="0 0 24 12" width="22" height="11"><path d="M7 1 2 6l5 5M17 1l5 5-5 5" fill="none" stroke="currentColor" stroke-width="1.4"/></svg></span></span>'
            f'<input type="range" min="0" max="100" value="50" aria-label="{e(name)}: dolu ve boş hâlini karşılaştır" '
            'oninput="this.parentNode.style.setProperty(\'--pos\',this.value+\'%\')"></div>')


INSIDE = {
    "orbit": "Kaydırıp bak: solda dolu, sağda boş. Isı yalıtımlı astar, kapağın altında file cep, kaşık için ayrı göz.",
    "orbit-lux": "Kaydırıp bak: solda dolu, sağda boş. Isı yalıtımlı astar, kapağın altında file cep, kaşık için ayrı göz.",
}
INSIDE_BAG = ("Kaydırıp bak: solda dolu, sağda boş. Biberonlar ısı yalıtımlı gözlerde, emzik kendi cebinde, kirli bezler "
              "fermuarlı su geçirmez torbada, anahtar kancasında. Her şeyin bir yeri var.")


def inside_section(p, band=False):
    c = compare(p["id"], p["name"])
    if not c:
        return ""
    t = INSIDE.get(p["id"], INSIDE_BAG)
    cls = ' class="band"' if band else ""
    return (f'<section{cls}><div class="wrap split ba-split"><div>{c}</div><div>'
            f'<h2>Dolu da düzenli, boş da.</h2><p class="lead">{e(t)}</p></div></div></section>\n')


# ---------- shared parts ----------
def buy_block(p):
    if p.get("soon"):
        return (ext(CFG["instagram"], "Instagram'da takip et", "btn")
                + '<p class="fine">Yakında. Çıktığında ilk Instagram\'da duyuracağız.</p>')
    direct = bool(CFG["product_links"].get(p["id"]))
    return (ext(buy_url(p), "Trendyol'da incele" if direct else "Trendyol mağazasında gör", "btn")
            + '<p class="fine">' + ("" if direct else "Trendyol'daki Spacehugo mağazası açılır; modeli oradan seçersin. ")
            + 'Satın alma, kargo ve iade Trendyol güvencesiyle.</p>')


def sticky_buy(p):
    """Phone-only bar that keeps the way to Trendyol in view while the page scrolls."""
    if p.get("soon"):
        act = ext(CFG["instagram"], "Takip et", "btn")
    else:
        act = ext(buy_url(p), "Trendyol'da gör", "btn")
    return f'<div class="buybar" aria-label="{e(p["name"])} satın alma"><div><b>{e(p["name"])}</b><span>{e(p["short"])}</span></div>{act}</div>\n'


ARROW = ('<svg class="out" viewBox="0 0 12 12" width="11" height="11" aria-hidden="true">'
         '<path d="M3.5 2.5h6v6M9.5 2.5l-7 7" fill="none" stroke="currentColor" stroke-width="1.2"/></svg>')


def ext(url, label, cls="", arrow=True):
    """A link that leaves the site (Trendyol, Instagram): opens in a new tab and says so."""
    c = f' class="{cls}"' if cls else ""
    return (f'<a{c} href="{e(url)}" target="_blank" rel="noopener">{label}{ARROW if arrow else ""}'
            '<span class="sr"> (yeni sekmede açılır)</span></a>')


def buy_url(p):
    return CFG["product_links"].get(p["id"]) or CFG["store_url"]


def swatches(names):
    """Small colour dots on cards (decorative; the card itself is the link)."""
    return '<span class="sw" aria-hidden="true">' + "".join(f'<i style="background:{COLORS[n]}"></i>' for n in names) + "</span>"


def tones(names, shown):
    """The colour range on a product page, as a plain list (not a picker: photos show one colour)."""
    li = "".join(f'<li><i style="background:{COLORS[n]}"></i>{e(n)}</li>' for n in names)
    return (f'<div class="colors"><small>Fotoğraflardaki renk: <b>{e(shown)}</b> · {len(names)} renkte üretilir</small>'
            f'<ul class="tones">{li}</ul></div>')


NUDGE = """<script>
(()=>{if(matchMedia('(prefers-reduced-motion: reduce)').matches||!('IntersectionObserver' in window))return;
const io=new IntersectionObserver(es=>es.forEach(en=>{if(!en.isIntersecting)return;io.unobserve(en.target);
const b=en.target,i=b.querySelector('input'),k=[50,38,62,50];let s=null;
const f=t=>{s??=t;const p=Math.min((t-s)/1400,1),seg=Math.min(Math.floor(p*3),2),q=p*3-seg,e=1-Math.pow(1-q,3),v=k[seg]+(k[seg+1]-k[seg])*e;
if(i.dataset.touched)return;b.style.setProperty('--pos',v+'%');i.value=v;if(p<1)requestAnimationFrame(f)};requestAnimationFrame(f)}),{threshold:.6});
document.querySelectorAll('.ba').forEach(b=>{b.querySelector('input').addEventListener('pointerdown',e=>e.target.dataset.touched=1);io.observe(b)})})();
</script>
"""


def head(title, desc, path, extra=""):
    canon = CFG["base_url"].rstrip("/") + "/" + ("" if path == "index.html" else path)
    return f"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="claude:search" content="Spacehugo bebek bakım çantaları markasının web sitesi. Koleksiyonu, ürün fotoğraflarını, özelliklerini ve sık sorulan soruları gösterir; satın alma Trendyol mağazasına yönlendirir. Kırık beyaz zeminli, serif başlıklı sakin ve şık bir moda markası sitesi.">
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{e(canon)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Spacehugo">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{e(canon)}">
<meta property="og:image" content="{e(CFG['base_url'].rstrip('/'))}/img/og.jpg">
<meta property="og:locale" content="tr_TR">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#F7F5F1">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="artifact-thumbnail" href="img/og.jpg">
<link rel="preload" href="fonts/cormorant-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/jost-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="site.css">
{extra}</head>
<body>
"""


NAV = [("index.html#koleksiyon", "Koleksiyon"), ("pets.html", "Pets"), ("hikayemiz.html", "Hikâyemiz"), ("index.html#sss", "SSS"), ("iletisim.html", "İletişim")]


def header(cur=""):
    nav = "".join(f'<a href="{h}"{" aria-current=page" if h == cur else ""}>{t}</a>' for h, t in NAV)
    panel = "".join(f'<a href="{h}">{t}</a>' for h, t in NAV) + ext(CFG["store_url"], "Trendyol mağazası")
    return f"""{ext(CFG['store_url'], "Spacehugo ürünleri Trendyol mağazamızda", "note")}
<header><div class="wrap bar">
<details class="menu"><summary aria-label="Menü"><span></span></summary><nav class="panel" aria-label="Mobil menü">{panel}</nav></details>
<nav aria-label="Ana menü">{nav}</nav>
<a class="brand" href="index.html" aria-label="Spacehugo ana sayfa"><img class="light-only" src="img/spacehugo-wordmark-charcoal.svg" alt="spacehugo" width="168" height="28"><img class="dark-only" src="img/spacehugo-wordmark-linen.svg" alt="spacehugo" width="168" height="28"></a>
<div class="tools"><span class="hide-m">{ext(CFG['instagram'], "Instagram", arrow=False)}</span>{ext(CFG['store_url'], "Mağaza", "btn sm")}</div>
</div></header>
<main id="main">
"""


def footer():
    prods = "".join(f'<li><a href="urun-{p["id"]}.html">{e(p["name"])}</a></li>' for p in PRODUCTS)
    return f"""</main>
<footer><div class="wrap">
<div class="foot">
<div class="about"><img class="brandimg light-only" src="img/spacehugo-wordmark-charcoal.svg" alt="spacehugo" width="170" height="29"><img class="brandimg dark-only" src="img/spacehugo-wordmark-linen.svg" alt="spacehugo" width="170" height="29">
<p>Stil sahibi anneler, mutlu bebekler. Günün her anına eşlik eden bebek bakım çantaları.</p>
<img class="seal" src="img/hugo-seal.svg" alt="Hugo, Spacehugo'nun mührü" width="56" height="56"></div>
<div><h4>Koleksiyon</h4><ul>{prods}</ul></div>
<div><h4>Yardım</h4><ul><li><a href="index.html#sss">Sık sorulan sorular</a></li><li><a href="iletisim.html">İletişim</a></li><li>{ext(CFG['store_url'], "Trendyol mağazası")}</li></ul></div>
<div><h4>Takip et</h4><ul><li>{ext(CFG['instagram'], "Instagram")}</li><li>{ext(CFG['facebook'], "Facebook")}</li></ul></div>
</div>
<div class="legal"><span>© {date.today().year + (1 if date.today().month == 12 else 0)} Spacehugo. Tüm hakları saklıdır.</span><span><a href="kvkk.html">KVKK aydınlatma metni</a> · <a href="cerez.html">Çerez politikası</a></span></div>
</div></footer>
{NUDGE}</body>
</html>
"""


def write(name, body):
    (DIST / name).write_text(body)


def card(p, eager=False):
    a, _ = first(p["id"], "c1-front")
    b, _ = first(p["id"], *p["hover"])
    imgs = img(a, f'{p["name"]}, {p["main_color"]}', "(max-width:1100px) 50vw, 25vw", lazy=not eager) + img(b, f'{p["name"]} ortamda', "(max-width:1100px) 50vw, 25vw")
    return f"""<a class="card" href="urun-{p['id']}.html"><div class="im">{imgs}</div>
<div class="cap"><h3>{e(p['name'])}</h3><p class="short">{e(p['short'])}</p><div class="meta"><span>{e(p['type'])}</span>{swatches(p['colors'])}</div></div></a>"""


def hero_media(poster):
    """Hero video when photos/video/hero.mp4 exists, else the hero photo."""
    alt = "Sırtında Luna Lux çantayla bebeğini taşıyan bir anne, güneşli taş sokakta"
    vid = PHOTOS / "video/hero.mp4"
    if not vid.exists():
        return img(poster, alt, "(max-width:900px) 100vw, 55vw", lazy=False)
    (DIST / "video").mkdir(exist_ok=True)
    shutil.copy(vid, DIST / "video/hero.mp4")
    shutil.copy(PHOTOS / "video/hero-poster.jpg", DIST / "video/hero-poster.jpg")
    alt = "Bir anne Luna Lux çantayı bez, biberon ve mamayla hazırlayıp bebek arabasının tutamacına asıyor; bebek arabada gülümsüyor"
    return (f'<video autoplay muted loop playsinline preload="auto" poster="video/hero-poster.jpg" aria-label="{e(alt)}" '
            f'style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover"><source src="video/hero.mp4" type="video/mp4"></video>')


def fit_table(items):
    """'Which bag for me': one row per model, facts from products.py only."""
    spec = lambda p, k: next((v for kk, v in p["specs"] if kk == k), "")
    rows = "".join(f'<tr><th scope="row"><a href="urun-{p["id"]}.html">{e(p["name"])}</a></th><td>{e(p["short"])}</td>'
                   f'<td>{e(spec(p, "Ölçü"))}</td><td>{e(spec(p, "Yüzey") or spec(p, "Malzeme"))}</td></tr>' for p in items)
    return ('<details class="fit"><summary>Hangisi bana uygun? Modelleri karşılaştır</summary><div class="scroll"><table>'
            '<thead><tr><th scope="col">Model</th><th scope="col">Farkı</th><th scope="col">Ölçü</th><th scope="col">Malzeme</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div></details>')


# ---------- pages ----------
def home():
    ll = "luna-lux"
    hero, _ = first(ll, "c4-street")
    inside, _ = first(ll, "c2-interior")
    wide, _ = first(ll, "c4-pram")
    orbit_use, oshot = first("orbit", "c4-picnic", "c4-kitchen")
    split2 = orbit_use or first(ll, "c4-changing")[0]
    ig = [first(*x)[0] for x in ((ll, "c3-nursery"), ("luna", "c4-stairs"), (ll, "c2-set"), ("atlas", "c4-commute"), (ll, "c3-hallway"), (ll, "c4-changing"))]
    ig = [x for x in ig if x][:4]
    faq = [
        ("Spacehugo ürünlerini nereden satın alabilirim?", "Ürünlerimizin tamamı Trendyol'daki Spacehugo mağazasında. Sitedeki Trendyol düğmeleri mağazamızı yeni sekmede açar; modeli oradan seçersin."),
        ("Kargo ve iade nasıl işliyor?", "Siparişin Trendyol üzerinden kargolanır. İade ve değişim, Trendyol'un iade koşullarına göre uygulama ya da site üzerinden yapılır."),
        ("Bebek bakım çantaları bebek arabasına takılabiliyor mu?", "Evet. Bütün bebek bakım çantalarımız, metal fırdöndü kancalı iki vegan deri puset askısıyla gelir. Cırtlı askılar gibi kaymaz; çanta asılıyken de gözlerine rahatça ulaşırsın."),
        ("Çantalarda hangi malzemeler kullanılıyor?", "Lux modellerde mikrofiber tabanlı, ince damarlı mat vegan deri; diğerlerinde mat, su itici naylon twill ve vegan deri detaylar. Fermuarlar YKK metal dişli, bütün metal detaylar fırçalanmış açık altın. İçte açık renk, silinebilir imza astarımız var; her şeyi kolayca görürsün."),
        ("Kutudan neler çıkıyor?", "Bebek bakım çantaları; hafızalı köpüklü alt açma pedi, iki puset askısı ve pamuklu toz torbasıyla, hediye kutusunda gelir. Vega'nın setinde ayrıca mini el çantası ve kirli çantası var."),
        ("Orbit yemeği ne kadar sıcak ya da soğuk tutar?", "Orbit'in termal astarı, dış hava koşullarına bağlı olarak yemeği yaklaşık 4–6 saat sıcak ya da soğuk tutar."),
        ("Atlas'a hangi boyutta bilgisayar sığar?", "15,6 inç ve daha küçük dizüstü bilgisayarlar için süngerli bir bölmesi vardır."),
        ("Hangi çanta bana uygun?", "Tek çanta istiyorsan Luna Lux ya da Luna; her şeyi bir bakışta görmek istersen bavul gibi açılan Nova; alt açma pedi, mini el çantası ve kirli çantasıyla tam set istersen Vega; işe bilgisayarla gidiyorsan 15,6 inç laptop bölmeli Atlas. Ölçüler koleksiyonun altındaki tabloda."),
        ("Sorum burada yok, kime ulaşabilirim?", "Instagram'dan mesaj atabilir ya da e-posta gönderebilirsin; İletişim sayfasında tüm kanallar yazıyor."),
    ]
    bags = [p for p in PRODUCTS if p["group"] == "bag"]
    lunch = [p for p in PRODUCTS if p["group"] == "lunch"]
    ld = {"@context": "https://schema.org", "@type": "Organization", "name": "Spacehugo", "url": CFG["base_url"],
          "logo": CFG["base_url"].rstrip("/") + "/img/spacehugo-wordmark-charcoal.svg", "sameAs": [CFG["instagram"], CFG["facebook"]]}
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    extra = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n<script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>\n'
    b = head("Spacehugo · Bebek bakım çantaları", "Stil sahibi anneler, mutlu bebekler. Spacehugo'nun sade ve şık bebek bakım çantaları, termal yemek çantası ve laptop sırt çantası.", "index.html", extra)
    b += header()
    b += f"""<section class="hero" style="padding:0">
<div class="txt">
<h1>Stil sahibi anneler, mutlu bebekler.</h1>
<p class="lead">Yıllarca taşınacak bebek bakım çantaları: mat vegan deri, açık altın detaylar ve her şeyin yerini bilen bir iç düzen. Sen yalnızca gününe odaklan.</p>
<div class="acts"><a class="btn" href="#koleksiyon">Koleksiyonu keşfet</a>{ext(CFG['store_url'], "Trendyol mağazası", "btn ghost")}</div></div>
<figure>{hero_media(hero)}</figure>
</section>

<section id="koleksiyon"><div class="wrap">
<div class="head"><h2>Koleksiyon</h2><p>Bebek bakım çantalarından yemek ve laptop çantalarına, aynı sakin çizgide yedi model; her biri sekiz sakin renkten seçilmiş tonlarda.</p></div>
<h3 class="group">Bebek bakım sırt çantaları</h3>
<div class="grid five">{"".join(card(p, i < 2) for i, p in enumerate(bags))}</div>
{fit_table(bags)}
<div class="grid lunch"><div class="lunch-txt"><h3 class="group">Termal yemek çantaları</h3><p>Bebeğinin öğünü de seninki de yaklaşık 4–6 saat sıcak ya da soğuk. Sırt çantasının yanına, bebek arabasına, omza.</p></div>{"".join(card(p) for p in lunch)}</div>
</div></section>

<section class="band"><div class="wrap split">
<figure>{compare(ll, "Luna Lux") or img(inside, "Luna Lux'un açık ana gözünde düzenli duran müslin, bez ve biberon", "(max-width:900px) 100vw, 50vw")}</figure>
<div class="txt"><h2>Her şeyin bir yeri var.</h2>
<p class="lead">Kaydırıp bak: aynı çanta dolu ve boş. Biberon, bez, ıslak mendil, telefonun. Spacehugo çantalarında her biri kendi gözünde bekler; aradığını tek elle bulursun.</p>
<ul class="feats"><li><b>Isı yalıtımlı biberon gözleri</b><span>Biberonlar kendi bölmelerinde, sıcaklıkları korunarak taşınır.</span></li>
<li><b>Açık renk imza astar</b><span>İçi aydınlık ve silinebilir; çantanın dibindeki emziği bile ilk bakışta görürsün.</span></li>
<li><b>Emzik ve kirli bez ayrı</b><span>Emzik içi silinebilir kendi cebinde; kirli bezler fermuarlı, su geçirmez torbada. Temizle kirli hiç karışmaz.</span></li>
<li><b>Kutudan çıkan set</b><span>Hafızalı köpüklü alt açma pedi, metal kancalı puset askıları ve pamuklu toz torbası.</span></li></ul>
<a class="link" href="urun-luna-lux.html">Luna Lux'u incele</a></div>
</div></section>

<section class="pair-sec"><div class="wrap pair">
<figure>{img(wide, "Parkta bebek arabasının sapına asılı Luna Lux ve bebeğine eğilen anne", "(max-width:700px) 100vw, 50vw")}<figcaption>Parkta · Luna Lux, kum</figcaption></figure>
<figure>{img(first(ll, "c4-changing")[0], "Luna Lux'un alt açma pedinde bebeğinin bezini değiştiren anne", "(max-width:700px) 100vw, 50vw")}<figcaption>Evde · alt açma pedi setle gelir</figcaption></figure>
</div></section>

<section><div class="wrap split rev">
<figure>{img(split2, "Orbit termal yemek çantasıyla piknikte anne ve bebeği" if orbit_use else "Luna Lux açıkken bebeğinin bezini değiştiren anne", "(max-width:900px) 100vw, 50vw")}</figure>
<div class="txt"><h2>Öğün vakti, nerede olursan.</h2>
<p class="lead">Orbit'in termal astarı bebeğinin mamasını da senin öğününü de yaklaşık 4–6 saat sıcak ya da soğuk tutar. Kısa sapları ve uzun askısıyla her çantanın yanına yakışır.</p>
<a class="link" href="urun-orbit.html">Orbit'i incele</a></div>
</div></section>

<section class="band"><div class="wrap values">
<div><h3>Sakin şıklık</h3><p>Tek renk gövdeler, ton sür ton biyeler, fırçalanmış açık altın detaylar. Sezonla eskimeyen sade biçimler.</p></div>
<div><h3>Kalıcı malzeme</h3><p>YKK metal dişli fermuarlar, kenarı boyanmış vegan deri, her bağlantıda punteriz. Her gün kullanılmak için yapıldı.</p></div>
<div><h3>Düşünülmüş detay</h3><p>Isı yalıtımlı biberon gözleri, mıknatıslı ıslak mendil cebi, anahtar kordonu, valiz geçişi. Her şeyin bir yeri var.</p></div>
</div></section>

<section id="sss"><div class="wrap faq">
<div><h2>Sık sorulan sorular</h2></div>
<div>{"".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faq)}</div>
</div></section>

<section class="band"><div class="wrap">
<div class="quote"><h2>Günün güzel anlarını birlikte paylaşalım.</h2>
{ext(CFG['instagram'], "Instagram'da takip et · " + e(CFG['instagram_handle']), "btn ghost")}</div>
<div class="ig" style="margin-top:48px">{"".join(f'<a href="{e(CFG["instagram"])}" target="_blank" rel="noopener">{img(x, "Spacehugo Instagram görseli (yeni sekmede açılır)", "(max-width:700px) 50vw, 25vw")}</a>' for x in ig)}</div>
</div></section>
"""
    b += footer()
    write("index.html", b)


def product(p, pool=None):
    pool = pool or PRODUCTS
    pid = p["id"]
    pet = p in PETS
    shots = [(s, a) for s, a in p["gallery"] if photo(pid, s)]
    if not shots:
        warnings.append(f"{pid}: no photos yet, page skipped")
        return False
    if len(shots) % 2 == 0:
        shots = shots[:-1]  # first photo spans two columns; keep the rest in full rows
    gal = "".join(f"<figure>{img(photo(pid, s), a, '(max-width:900px) 86vw, ' + ('56vw' if i == 0 else '28vw'), lazy=i > 0)}</figure>" for i, (s, a) in enumerate(shots))
    specs = "".join(f"<dt>{e(k)}</dt><dd>{e(v)}</dd>" for k, v in p["specs"])
    feats = "".join(f"<li>{e(f)}</li>" for f in p["features"])
    top4 = "".join(f"<li>{e(f)}</li>" for f in p["features"][:4])
    det = [(photo(pid, s), t, d) for s, t, d in p["details"] if photo(pid, s)]
    use = [(photo(pid, s), t, d) for s, t, d in p["use"] if photo(pid, s)]
    trio = lambda xs: "".join(f'<figure>{img(x, t, "(max-width:800px) 100vw, 33vw")}<figcaption><b>{e(t)}</b><span>{e(d)}</span></figcaption></figure>' for x, t, d in xs)
    others = sorted((o for o in pool if o["id"] != pid), key=lambda o: o["group"] != p["group"])[:3]
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Ana sayfa", "item": CFG["base_url"]},
        {"@type": "ListItem", "position": 2, "name": p["name"], "item": CFG["base_url"].rstrip("/") + f"/urun-{pid}.html"}]}
    b = head(f"{p['name']} · {p['type']} · Spacehugo", p["meta"], f"urun-{pid}.html",
             f'<script type="application/ld+json">{json.dumps(crumbs, ensure_ascii=False)}</script>\n')
    b += header()
    b += f"""<div class="wrap"><nav class="crumbs" aria-label="Konum"><a href="index.html">Ana sayfa</a> / {'<a href="pets.html">Spacehugo Pets</a>' if pet else '<a href="index.html#koleksiyon">Koleksiyon</a>'} / {e(p['name'])}</nav>
<div class="pdp">
<div class="gal" aria-label="{e(p['name'])} fotoğrafları">{gal}</div>
<div class="info">
<h1>{e(p['name'])}</h1>
<p class="type">{e(p['type'])} · {e(p['short'])}</p>
<p class="lead">{e(p['lead'])}</p>
{tones(p['colors'], p['main_color'])}
{buy_block(p)}
<ul class="top4">{top4}</ul>
<div class="acc">
<details><summary>Tüm özellikler</summary><ul>{feats}</ul></details>
<details><summary>Ürün bilgileri</summary><dl>{specs}</dl></details>
{"" if p.get("soon") else "<details><summary>Kargo ve iade</summary><p>Siparişin Trendyol üzerinden kargolanır. İade ve değişim Trendyol'un iade koşullarına göre yapılır.</p></details>"}
</div>
</div>
</div></div>
"""
    b += inside_section(p)
    if det:
        b += f'<section class="band"><div class="wrap"><div class="head"><h2>Yakından</h2><p>{e(p["detail_intro"])}</p></div><div class="trio">{trio(det)}</div></div></section>\n'
    if use:
        b += f'<section><div class="wrap"><div class="head"><h2>Hayatın içinde</h2><p>{e(p["use_intro"])}</p></div><div class="trio">{trio(use)}</div></div></section>\n'
    b += f'<section class="band"><div class="wrap"><div class="head"><h2>{"Spacehugo Pets" if pet else "Benzer modeller"}</h2><a class="link" href="{"pets.html" if pet else "index.html#koleksiyon"}">{"Pets sayfası" if pet else "Bütün koleksiyon"}</a></div><div class="grid three">{"".join(card(o) for o in others)}</div></div></section>\n'
    b += sticky_buy(p)
    b += footer()
    write(f"urun-{pid}.html", b.replace("<body>", '<body class="pdp-page">', 1))
    return True


def text_page(name, title, desc, inner, cur=""):
    b = head(f"{title} · Spacehugo", desc, name) + header(cur) + f'<article class="page">{inner}</article>\n' + footer()
    write(name, b)


def blank(v, label):
    if not v:
        warnings.append(f"config.json: {label} is empty")
        return "…"
    return e(v)


def pages():
    story, _ = first("luna-lux", "c3-nursery")
    text_page("hikayemiz.html", "Hikâyemiz", "Spacehugo, anneliğin ilk yıllarını şıklıktan ödün vermeden yaşamak isteyen kadınlar için bebek bakım çantaları tasarlar.", f"""
<h1>Annelik bir telaş değil, yeni bir stil.</h1>
<p class="lead">Spacehugo, anneliğin ilk yıllarını şıklıktan ödün vermeden yaşamak isteyen kadınlar için kuruldu.</p>
<figure style="margin:40px 0">{img(story, "Bebek odasında meşe bankın üzerinde Luna Lux", "(max-width:760px) 100vw, 760px")}</figure>
<p>Bebekle geçen bir gün; biberonlar, bezler, küçük oyuncaklar ve bitmeyen bir “bir şey unuttum mu?” sorusuyla dolu. Biz bu soruyu sadeleştirmek istedik. Her çantamız, içindekilerin kendi yerinde beklediği, dışarıdan ise sakin ve zarif görünen bir eşlikçi olarak tasarlandı.</p>
<p>Moda ile işlevi birbirinin karşısına koymuyoruz. Yumuşak tonlar, sade biçimler ve özenli detaylar, sabah kahvesinden parktaki öğleden sonraya kadar aynı çantayla rahat hissetmen için.</p>
<div class="hugo"><img src="img/hugo-seal.svg" alt="Hugo, Spacehugo'nun kıvırcık tüylü mührü" width="160" height="160">
<div><h2>Hugo</h2>
<p>Mührümüzdeki kıvırcık dost Hugo, her çantamızın küçük imzası. Sevgiyle sarılmanın, “hug”ın, markamızdaki karşılığı.</p></div></div>
<h2>Bize ulaş</h2>
<p>Önerilerini, sorularını ve çantanla en sevdiğin anları duymak isteriz. <a href="iletisim.html">İletişim sayfasından</a> bize yazabilirsin.</p>""", "hikayemiz.html")

    text_page("iletisim.html", "İletişim", "Spacehugo ile iletişime geç: Instagram, e-posta ve Trendyol mağaza mesajları.", f"""
<h1>Buradayız.</h1>
<p class="lead">Ürünlerimizle ilgili her sorunda sana yardımcı olmaktan mutluluk duyarız.</p>
<div class="contact">
<a href="{e(CFG['instagram'])}" target="_blank" rel="noopener"><b>Instagram</b><span>{e(CFG['instagram_handle'])} hesabına mesaj gönder.</span></a>
<div><b>E-posta</b><span>{e(CFG['email'])}</span></div>
<a href="{e(CFG['store_url'])}" target="_blank" rel="noopener"><b>Siparişler</b><span>Sipariş, kargo ve iade için Trendyol'daki mağaza mesajlarını kullan.</span></a>
<a href="{e(CFG['facebook'])}" target="_blank" rel="noopener"><b>Facebook</b><span>Spacehugo sayfasını takip et.</span></a>
</div>""", "iletisim.html")

    title = blank(CFG["company_title"], "company_title")
    addr = blank(CFG["company_address"], "company_address")
    text_page("kvkk.html", "KVKK aydınlatma metni", "Spacehugo kişisel verilerin korunması aydınlatma metni.", f"""
<h1>KVKK aydınlatma metni</h1>
<p>Bu metin, 6698 sayılı Kişisel Verilerin Korunması Kanunu (“KVKK”) uyarınca veri sorumlusu sıfatıyla {title} (“Spacehugo”) tarafından hazırlanmıştır. Adres: {addr}.</p>
<h2>Bu sitede hangi veriler işlenir?</h2>
<p>Bu web sitesi üyelik, sipariş ya da iletişim formu içermez; çerez veya ziyaretçi takip aracı kullanmaz. Siteyi gezerken senden kişisel veri toplamayız. Sitemizin barındırıldığı sunucu, güvenlik ve işletim amacıyla teknik erişim kayıtlarını (IP adresi, tarih ve saat, istenen sayfa) yasal süreler boyunca tutabilir.</p>
<h2>Bize yazdığında</h2>
<p>E-posta veya sosyal medya üzerinden bize ulaştığında paylaştığın ad, iletişim bilgisi ve mesaj içeriği yalnızca talebini yanıtlamak amacıyla, KVKK m.5/2-c ve m.5/2-f hükümlerine dayanılarak işlenir ve bu amaç için gereken süre boyunca saklanır.</p>
<h2>Siparişler</h2>
<p>Ürünlerimiz Trendyol üzerinden satılır. Sipariş, ödeme ve teslimat sürecindeki kişisel veriler Trendyol'un kendi aydınlatma metni ve gizlilik politikası kapsamında işlenir.</p>
<h2>Aktarım</h2>
<p>Kişisel verilerin, yasal yükümlülükler dışında üçüncü kişilerle paylaşılmaz. Sosyal medya üzerinden kurulan iletişimde ilgili platformun kendi koşulları geçerlidir.</p>
<h2>Hakların</h2>
<p>KVKK m.11 uyarınca verilerinin işlenip işlenmediğini öğrenme, bilgi talep etme, düzeltilmesini veya silinmesini isteme ve itiraz etme haklarına sahipsin. Başvurularını {e(CFG['email'])} adresine iletebilirsin.</p>
<p style="font-size:13px">Son güncelleme: {date.today().strftime('%d.%m.%Y')}</p>""")

    text_page("cerez.html", "Çerez politikası", "Spacehugo web sitesi çerez politikası.", """
<h1>Çerez politikası</h1>
<p class="lead">Bu web sitesi çerez kullanmaz.</p>
<p>Sitemizde reklam, analiz veya takip amaçlı çerez, piksel ya da benzeri bir teknoloji bulunmaz. Yazı tipleri ve görseller kendi sunucumuzdan yüklenir; ziyaretin üçüncü taraf hizmetlere aktarılmaz.</p>
<p>Instagram, Facebook veya Trendyol bağlantılarına tıkladığında ilgili sitelere geçersin; bu sitelerin kendi çerez politikaları geçerlidir.</p>
<p>İleride ölçüm veya reklam amaçlı çerez kullanmaya başlarsak bu politikayı güncelleyecek ve önceden onayını alacağız.</p>""")

    b = head("Sayfa bulunamadı · Spacehugo", "Aradığın sayfa bulunamadı.", "404.html") + header() + """<article class="page" style="text-align:center"><h1>Bu sayfa burada değil.</h1><p class="lead" style="margin:0 auto 32px">Aradığın sayfa taşınmış ya da kaldırılmış olabilir.</p><a class="btn" href="index.html">Ana sayfaya dön</a></article>\n""" + footer()
    write("404.html", b)


CLIMATE = [
    ("c3-kapi", "Aşağı inen yan kapı", "Üç kenardan açılır, düz yere iner; dostun kendi yürüyerek girer.", "Yere inmiş yan kapıdan çıkan bir Malta terrier"),
    ("c3-ust", "Oval üst file", "Fermuarla açılır; dostun başını çıkarır.", "Üstte yarı açık oval file"),
    ("c3-yuva", "Kış yuvası", "Termal iç duvar, peluş battaniye, yastık altında iklim pedi.", "Üstten açık çantada battaniyenin altında uyuyan köpek"),
]


def pets_page():
    built = [p for p in PETS if photo(p["id"], "c1-front")]
    if not built:
        return []
    hero, _ = first("sirius", "c4-airport", "c1-front")
    peek, _ = first("lyra", "c2-peek", "c4-street")
    b = head("Spacehugo Pets · Köpek taşıma çantaları", "Spacehugo Pets: kabine sığan ve şehirde taşınan, sessiz lüks köpek taşıma çantaları.", "pets.html")
    b += header("pets.html")
    b += f"""<section class="hero" style="padding:0">
<div class="txt">
<h1>Dostun da yanında, stilin de.</h1>
<p class="lead">Bebek çantalarımızın malzemesi, açık altın detayları ve sessiz şıklığı şimdi köpekler için: yan kapısı düz yere inen, üstten açılan iki doktor çantası. Uçakta koltuk altına sığan Sirius, şehirde elde taşınan Lyra.</p>
<div class="acts"><a class="btn" href="#pets-koleksiyon">Modelleri gör</a>{ext(CFG['instagram'], "Instagram'da takip et", "btn ghost")}</div></div>
<figure>{img(hero, "Havalimanında bavulun üstünde Sirius, file pencereden bakan küçük bir köpek", "(max-width:900px) 100vw, 55vw", lazy=False)}</figure>
</section>
<section id="pets-koleksiyon"><div class="wrap">
<div class="head"><h2>İki model, yakında</h2><p>Ölçüler, en fazla köpek ağırlığı ve havayolu bilgisi her sayfada açıkça yazılı.</p></div>
<div class="grid two">{"".join(card(p, True) for p in built)}</div>
</div></section>
<section class="band"><div class="wrap split">
<figure>{img(peek, "Lyra'nın açık üst filesinden başını çıkaran bir Malta terrier", "(max-width:900px) 100vw, 50vw")}</figure>
<div class="txt"><h2>Yandan da, üstten de.</h2>
<ul class="feats"><li><b>Yan kapı</b><span>Üç kenardan açılır, yere iner; dostun kendi yürüyerek girer.</span></li>
<li><b>Üstte oval file</b><span>Fermuarla açılır; dostunu üstten alırsın ya da başını çıkarıp dünyayı izler.</span></li>
<li><b>Emniyet kordonu ve kilitli fermuar</b><span>İçteki kordon göğüs tasmasına takılır; fermuar çekecekleri deri tırnağa kilitlenir.</span></li>
<li><b>Sarkmayan taban, yıkanır yastık</b><span>Çıkarılabilir taban levhası, hafızalı köpüklü peluş yastık.</span></li></ul></div>
</div></section>
<section><div class="wrap">
<div class="head"><h2>Yakından</h2><p>İki modelde de: aşağı inen file yan kapı, üstten açılan oval file, içte kış yuvası.</p></div>
<div class="trio">{"".join(f'<figure>{img(photo("lyra", s), a, "(max-width:800px) 100vw, 33vw")}<figcaption><b>{e(tt)}</b><span>{e(d)}</span></figcaption></figure>' for s, tt, d, a in CLIMATE if photo("lyra", s))}</div>
</div></section>
"""
    b += footer()
    write("pets.html", b)
    for p in built:
        product(p, PETS)
    return [p["id"] for p in built]


def statics(built):
    for f in ("spacehugo-wordmark-charcoal.svg", "spacehugo-wordmark-linen.svg", "hugo-seal.svg"):
        shutil.copy(BRAND / f, DIST / "img" / f)
    shutil.copy(BRAND / "hugo-seal.svg", DIST / "favicon.svg")
    shutil.copy(SRC / "site.css", DIST / "site.css")
    src = PHOTOS / "luna-lux/c3-nursery.png"
    im = Image.open(src).convert("RGB")
    w, h = im.size
    crop = im.crop((0, int(h * .25), w, int(h * .25) + int(w * 630 / 1200)))
    crop.resize((1200, 630), Image.LANCZOS).save(DIST / "img/og.jpg", quality=82, optimize=True)
    base = CFG["base_url"].rstrip("/")
    urls = ["", "hikayemiz.html", "iletisim.html", "kvkk.html", "cerez.html"] + [f"urun-{p}.html" for p in built]
    if (DIST / "pets.html").exists():
        urls.append("pets.html")
    (DIST / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
                                      "".join(f"<url><loc>{base}/{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    (DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n")


if __name__ == "__main__":
    (DIST / "img").mkdir(parents=True, exist_ok=True)
    built = [p["id"] for p in PRODUCTS if product(p)]
    PRODUCTS[:] = [p for p in PRODUCTS if p["id"] in built]
    for p in built:
        product(next(x for x in PRODUCTS if x["id"] == p))  # rebuild so "others" only lists built products
    home()
    pages()
    built += pets_page()
    statics(built)
    for k, v in CFG["product_links"].items():
        if not v:
            warnings.append(f"config.json: product_links.{k} is empty (button goes to the store)")
    print("built:", ", ".join(built))
    print("\n".join("WARN " + w for w in warnings))
