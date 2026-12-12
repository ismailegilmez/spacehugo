"""Product copy for the Spacehugo site. Facts come from the original listings; texts are written new.
Each photo id is a file in ~/dev/spacehugo/photos/<id>/<shot>.png; a missing photo is simply left out."""

COLORS = {
    "Siyah": "#1E1D1B", "Lacivert": "#25304A", "Gri melanj": "#8D8F91", "Taş bej": "#CDBFA8", "Bordo": "#6B2232",
    "Altın": "#C8AC78", "Bakır": "#B07454", "Pudra": "#E3C4BC",
    "Fuşya": "#D6337F", "Kırmızı": "#C62E2E", "Sarı": "#EDC62A", "Saks mavi": "#2F5DB5", "Mor": "#7E5AB5",
    "Turuncu": "#E0782B", "Fıstık yeşili": "#9CBF3B", "Pembe": "#E98FA3",
}

PACK = [("c1-front", "önden"), ("c1-back", "arkadan"), ("c1-left", "soldan"), ("c1-right", "sağdan")]


def gallery(name, color, extra):
    return [(s, f"{name}, {color.lower()}, {a} görünüm") for s, a in PACK] + extra


PRODUCTS = [
    dict(
        id="luna-lux", name="Luna Lux", type="Bebek bakım sırt çantası", main_color="Altın",
        colors=["Altın", "Bakır", "Pudra", "Siyah"], hover=["c3-nursery"],
        meta="Luna Lux: altın tonlu deri görünümlü bebek bakım sırt çantası. Isı yalıtımlı biberon gözleri, USB şarj girişi ve bebek arabası askıları.",
        lead="Altın tonlu deri görünümlü yüzeyi ve yumuşak hatlarıyla Luna Lux, günün her anına eşlik eden bir bakım çantası. İçinde her şeyin bir yeri var; dışında yalnızca sakin bir şıklık.",
        features=["Bebek ve anne eşyaları için düzenleyici iç ve dış gözler", "Ön bölmede ısı yalıtımlı biberon gözleri",
                  "Yan tarafta USB şarj girişi", "Bebek arabasına asmak için askılar", "Ayarlanabilir, dolgulu sırt askıları"],
        specs=[("Yüzey", "Deri görünümlü (suni deri)"), ("Model", "Sırt çantası"), ("Renkler", "Altın, bakır, pudra, siyah")],
        gallery=gallery("Luna Lux", "Altın", [("c3-nursery", "Bebek odasında meşe bankın üzerinde Luna Lux"), ("c3-hallway", "Antrede meşe konsolun üzerinde Luna Lux"), ("c2-interior", "Luna Lux'un açık ana gözü")]),
        detail_intro="Bir annenin gününe göre yerleşmiş detaylar.",
        details=[("c2-interior", "Düzenli ana göz", "Müslin, bez, biberon ve mendil kesesi kendi yerlerinde."),
                 ("c2-bottle", "Biberon gözleri", "Ön bölmedeki ısı yalıtımlı gözler biberonları ayrı tutar."),
                 ("c2-usb", "USB şarj girişi", "Telefonun yan cepte dururken içerdeki powerbank'ten şarj olur.")],
        use_intro="Sabah yürüyüşünden parktaki öğleden sonraya.",
        use=[("c4-street", "Şehirde", "Sırtta hafif, eller serbest."), ("c4-changing", "Evde", "Bez değişimi için gereken her şey bir uzanım mesafesinde."),
             ("c4-pram", "Parkta", "Bebek arabasına asılıyken de kullanışlı.")],
    ),
    dict(
        id="luna", name="Luna", type="Bebek bakım sırt çantası", main_color="Siyah",
        colors=["Siyah", "Lacivert", "Gri melanj", "Taş bej", "Bordo"], hover=["c3-armchair", "c3-bench"],
        meta="Luna: hafif tekstil bebek bakım sırt çantası. Ayrılabilen ısı yalıtımlı biberon taşıyıcı, USB şarj girişi ve bebek arabası askıları.",
        lead="Luna, kalabalık bir günü sadeleştirmek için tasarlandı. Hafif tekstil gövdesi, düzenleyici gözleri ve ayrılabilen biberon taşıyıcısıyla sabah çıkarken tek elle hazır.",
        features=["Bebek ve anne eşyaları için düzenleyici iç ve dış gözler", "Ayrılabilen, ısı yalıtımlı biberon taşıyıcı",
                  "Ön bölmede ısı yalıtımlı biberon gözleri", "Yan tarafta USB şarj girişi", "Bebek arabasına asmak için askılar"],
        specs=[("Malzeme", "Tekstil"), ("Model", "Sırt çantası"), ("Renkler", "Siyah, lacivert, gri melanj, taş bej, bordo")],
        gallery=gallery("Luna", "Siyah", [("c3-armchair", "Oturma odasında koltuğun yanında Luna"), ("c3-bench", "Antrede bankın üzerinde Luna"), ("c2-interior", "Luna'nın açık ana gözü")]),
        detail_intro="Günün koşturmacasında işini kolaylaştıran detaylar.",
        details=[("c2-interior", "Düzenli ana göz", "Her şey kendi yerinde, tek bakışta görünür."),
                 ("c2-bottle", "Biberon taşıyıcı", "Isı yalıtımlı taşıyıcı çantayla ya da tek başına kullanılır."),
                 ("c2-usb", "USB şarj girişi", "Telefonun yan cepte dururken şarj olur.")],
        use_intro="Kafeden arabaya, günün her durağında.",
        use=[("c4-cafe", "Kafede", "Biberon bir uzanım mesafesinde."), ("c4-stairs", "Şehirde", "Sırtta hafif, eller serbest."),
             ("c4-car", "Yolda", "Arabaya binerken omzunda.")],
    ),
    dict(
        id="orbit", name="Orbit", type="Termal yemek çantası", main_color="Fuşya",
        colors=["Fuşya", "Siyah", "Kırmızı", "Sarı", "Saks mavi", "Mor", "Turuncu", "Fıstık yeşili"], hover=["c3-kitchen", "c3-pram"],
        meta="Orbit: yemeği yaklaşık 4–6 saat sıcak ya da soğuk tutan termal yemek çantası. 29 × 21 × 14 cm, 294 g, sekiz renk.",
        lead="Bebeğinin öğünü de seninki de yola hazır. Orbit'in termal astarı yemeği hava koşullarına göre yaklaşık 4–6 saat sıcak ya da soğuk tutar.",
        features=["Isı yalıtımlı termal astar", "Kaşık ve çatal için iç göz", "Önde kapaklı cep",
                  "Ayarlanabilir uzun omuz askısı, metal bağlantılar", "Kısa el sapları"],
        specs=[("Ölçü", "29 × 21 × 14 cm"), ("Ağırlık", "294 g"), ("Termal koruma", "Yaklaşık 4–6 saat"), ("Renkler", "8 renk")],
        gallery=gallery("Orbit", "Fuşya", [("c3-kitchen", "Mutfak tezgâhında Orbit"), ("c3-pram", "Bebek arabasına asılı Orbit"), ("c2-packed", "Orbit'in içinde yemek kapları")]),
        detail_intro="Öğünü taze tutan ayrıntılar.",
        details=[("c2-thermal", "Termal astar", "Yansıtıcı astar sıcağı ve soğuğu içeride tutar."),
                 ("c2-packed", "Geniş iç hacim", "Mama kapları, termos ve kaşık bir arada."),
                 ("c2-strap", "Uzun askı", "Metal bağlantılı askı çıkarılıp takılabilir.")],
        use_intro="Parkta, mutfakta, yolda.",
        use=[("c4-picnic", "Piknikte", "Mama vakti, ağaçların altında."), ("c4-shoulder", "Yolda", "Uzun askısıyla omuzda."),
             ("c4-kitchen", "Evde", "Sabah hazırlığı birkaç dakikada.")],
    ),
    dict(
        id="atlas", name="Atlas", type="Laptop sırt çantası", main_color="Pembe",
        colors=["Pembe", "Siyah", "Kırmızı", "Turuncu", "Mor"], hover=["c3-desk", "c3-window"],
        meta="Atlas: 15,6 inçe kadar laptoplar için süngerli bölmeli, suya dayanıklı laptop sırt çantası. 42 × 35 × 14 cm, 666 g.",
        lead="Çalışan annenin günlük çantası. Atlas bilgisayarı, matarayı ve kişisel eşyaları tek gövdede düzenler; ayrı bir çantaya gerek bırakmaz.",
        features=["15,6 inçe kadar laptoplar için süngerli bölme", "Suya dayanıklı kumaş", "Yan tarafta termal kaplı matara gözü",
                  "İçte 2 fileli ve 1 fermuarlı göz, önde 2 göz", "Sırtta gizli fermuarlı göz", "Bavul askısı ve hava yastıklı omuz askıları"],
        specs=[("Ölçü", "42 × 35 × 14 cm"), ("Ağırlık", "666 g"), ("Laptop", "15,6 inçe kadar"), ("Renkler", "5 renk")],
        gallery=gallery("Atlas", "Pembe", [("c3-desk", "Çalışma odasında Atlas"), ("c3-window", "Pencere önünde Atlas"), ("c2-laptop", "Atlas'ın süngerli laptop bölmesi")]),
        detail_intro="İş gününü ve anneliği aynı çantada toplayan detaylar.",
        details=[("c2-laptop", "Laptop bölmesi", "15,6 inçe kadar bilgisayarlar süngerli bölmede korunur."),
                 ("c2-bottle", "Matara gözü", "Yan cepteki termal kaplı göz içeceğini taşır."),
                 ("c2-back", "Sırt paneli", "Bavul askısı ve gizli fermuarlı göz.")],
        use_intro="Evden ofise, ofisten parka.",
        use=[("c4-office", "Evde çalışırken", "Her şey masanın hemen yanında."), ("c4-commute", "Yolda", "Sırtta Atlas, önde bebek arabası."),
             ("c4-cafe", "Kafede", "Kısa bir mola, iki iş birden.")],
    ),
]
