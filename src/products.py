"""Spacehugo's five bags: The Hugo Carrier with its colours, then the other three (BAGS).
Carrier photos: ~/dev/spacehugo/photos/carrier-v3/<file>.png (corrected construction, 2026-12-27)."""

CARRIER = dict(
    name="The Hugo Carrier",
    type="Köpek taşıma çantası",
    size="50 × 30 × 35 cm",
    meta="The Hugo Carrier: altı yüzü sert, kenarları kesintisiz köpek taşıma çantası. Üstten açılan file, aşağı inen tek kapı, "
         "gizli AirTag gözü, emniyet kemeri ilmekleri, numaralı plaka; yanında yatak, tasma, AirTag tutucu ve pasaport kılıfı hediye. Mikrofiber vegan deri, dokuz renk.",
)

# slug, Turkish name, surface, photo stem, swatch colour
COLORS = [
    ("zumrut", "Zümrüt", "Mikrofiber vegan deri", "01_zumrut_yesili_on_sol_capraz_hero", "#1F4A35"),
    ("safir", "Safir", "Süet görünümlü mikrofiber", "21_renk_safir_lacivert_suet", "#1F2F6B"),
    ("yakut", "Yakut", "Süet görünümlü mikrofiber", "22_renk_yakut_kirmizisi_suet", "#7A1424"),
    ("ahududu", "Ahududu", "Mikrofiber vegan deri", "23_renk_fusya_ahududu_pembe", "#C2285E"),
    ("sampanya", "Şampanya", "Mikrofiber vegan deri", "24_renk_sampanya_inci", "#E3D8C3"),
    ("tutun", "Tütün", "Süet görünümlü mikrofiber", "25_renk_tutun_suet", "#8A5530"),
    ("siyah", "Siyah çakıl", "Çakıl dokulu mikrofiber vegan deri", "26_renk_siyah_cakil", "#1C1B1A"),
    ("pudra", "Pudra kroko", "Kroko baskılı mikrofiber vegan deri", "27_renk_inci_pudra_croco", "#E7B8B5"),
    ("cikolata", "Çikolata", "Mikrofiber vegan deri", "28_renk_koyu_cikolata", "#3E2A22"),
]

BUILD = [  # construction story: photo, title, text
    ("08_zumrut_yesili_sol_yan_profil", "Tek kapı, aşağı iner",
     "Yalnız sol yan açılır. Fermuarı çerçevenin içinde üç kenardan dolanır, alt kenarı menteşedir; kapı yere iner, dostun kendi yürüyerek girer."),
    ("10_zumrut_yesili_ustten_ic_mekan", "Üstte kendi filesi",
     "Üst yüzün içinde, kenarlardan uzakta kendi fermuarıyla açılır. Açılınca file kendi üstüne rulo olur; dostun başını çıkarıp seni görür."),
    ("18_zumrut_yesili_makro_fermuar_fitil", "Her yüz kendi çerçevesinde",
     "Altı yüzün hepsi sert levhalı ve biyeli. Hiçbir fermuar bir kenarı ya da köşeyi geçmez; çanta dolu da boş da biçimini korur."),
]

DETAILS = [
    ("05_zumrut_yesili_arka_cephe_acik", "Arkada iki fermuarlı cep", "Mama, tasma, aşı karnesi: her şeyin yeri belli."),
    ("19_zumrut_yesili_makro_valiz_bandi_cepler", "Valiz bandı", "Bavulunun sapına geçer, ellerin serbest kalır."),
    ("11_zumrut_yesili_alt_taban_5_ayak", "Beş metal ayak", "Taban yere değmez; kafede, otelde temiz kalır."),
    ("12_zumrut_yesili_omuz_askisi_takili", "Omuz askısı", "Ayarlanabilir, çıkarılabilir; elde ya da omuzda."),
]

LUX_FACE = "Mat mikrofiber vegan deri, ton sür ton biye"
METAL = "Fırçalanmış açık altın fermuar ve donanım"
PACK = [("c1-front", "önden"), ("c1-back", "arkadan"), ("c1-left", "yandan")]


def pack(name):
    return [(s, f"{name}, {a} görünüm") for s, a in PACK]


# The bags besides the carrier. `folder` is under ~/dev/spacehugo/photos; facts come from KATI-KURALLAR-3-CANTA.md.
BAGS = [
    dict(
        id="orbit-lux", folder="orbit-lux", nav="Yemek", name="Orbit Lux", type="Termal yemek çantası",
        meta="Orbit Lux: krem mat vegan deri termal yemek çantası. Gümüş yansıtıcı termal astar, önde fermuarlı ve büyüyebilen cep, çıkarılabilir omuz askısı. 29 × 21 × 14 cm.",
        lead="Krem rengi mat vegan deri, açık altın ayrıntılar, içinde termal astar. Öğününü yanında şıkça taşı.",
        features=["Gümüş yansıtıcı termal astar", "Yan yüzlere kadar inen çift başlı fermuar; kapak arkaya açılır",
                  "Önde fermuarlı, körüklü cep: doldukça büyür", "Kapağın içinde fermuarlı file cep", "İki rulo sap ve çıkarılabilir omuz askısı"],
        specs=[("Ölçü", "29 × 21 × 14 cm (en × boy × derinlik)"), ("Dış yüz", LUX_FACE), ("İç", "Gümüş yansıtıcı termal astar"),
               ("Donanım", METAL), ("Renk", "Krem")],
        gallery=pack("Orbit Lux") + [
            ("c2-pocket", "Fermuarlı, körüklü ön cep açık: telefon, anahtar ve kartlık sığar"),
            ("c2-lid", "Kapağın içindeki fermuarlı file cep"),
            ("c3-kitchen", "Mutfak tezgâhında Orbit Lux"),
            ("c4-office", "Ofiste, masada Orbit Lux'tan yemek kabını çıkaran bir kadın"),
            ("c4-walk", "Sokakta omuz askısıyla Orbit Lux taşıyan bir kadın")],
        compare=("c5-full", "c5-empty"),
        inside="Kaydırıp bak. Gümüş termal astar, kapağın içinde fermuarlı file cep. Kap, şişe ve meyve sahibinin; çantayla verilmez.",
    ),
    dict(
        id="ilac", folder="ilac", nav="İlaç", name="Ev İlaç Çantası", type="Ev için ilaç çantası",
        meta="Spacehugo ev ilaç çantası: adaçayı yeşili mat vegan deri, sekiz dik gözlü çıkarılabilir bölme, fermuarlı file cepler, termal astar. 29 × 21 × 14 cm.",
        lead="Evin ilaçları tek yerde, ayakta ve düzenli. Adaçayı yeşili, sakin; dolapta da tezgâhta da yerini bilir.",
        features=["Çıkarılabilir süngerli bölme: 2 sıra × 4 dik göz", "Şurup şişesi için lastik ilmek",
                  "Kapakta iki fermuarlı şeffaf file cep ve ince buz aküsü yeri", "Gümüş yansıtıcı termal astar",
                  "Önde kapaklı cep, iki sap ve çıkarılabilir omuz askısı"],
        specs=[("Ölçü", "29 × 21 × 14 cm (en × boy × derinlik)"), ("Dış yüz", LUX_FACE),
               ("İç", "Gümüş termal astar, krem süngerli çıkarılabilir bölme"), ("Donanım", METAL), ("Renk", "Adaçayı yeşili")],
        gallery=None, pattern="[0-9]*_ilac_*.png",     # every numbered shot in the folder
        alts={k: f"Ev İlaç Çantası, {v}" for k, v in {
            "on": "önden görünüm", "ic": "açık; şişeler ve kutular dik gözlerde", "mutfak": "mutfak tezgâhında, açık",
            "arka": "arkadan görünüm", "sol": "soldan görünüm", "sag": "sağdan görünüm", "klips": "askı kancası yakından",
            "termal": "kapak açılırken, gümüş termal astar", "raf": "komodinin üzerinde", "ofis": "masanın üzerinde", "seyahat": "yolculukta",
            "yuruyus": "yürüyüşte", "kapak": "kapaktaki fermuarlı file ceplerde blister ve termometre",
            "bolme": "süngerli bölme çıkarılırken", "ev": "evde, annesine ilacını veren bir kadın", "bos": "içi boş, bölmeleri görünüyor", "dolu": "içi dolu"}.items()},
        compare=("14_ilac_dolu", "13_ilac_bos"),
        inside="Kaydırıp bak. Her şişe ve kutu kendi gözünde; blister ve termometre kapakta.",
    ),
    dict(
        id="makyaj", folder="makyaj", nav="Makyaj", name="Seyahat Makyaj Çantası", type="Su geçirmez makyaj ve bakım çantası",
        meta="Spacehugo seyahat makyaj çantası: iki katlı, pudra rengi su geçirmez kumaş, silinebilir su geçirmez astar. Üst kapakta büyük fırçalar için yatay, alt katın kapağında dik fırça cepleri; her katın kendi fermuarı, sert taban. 24 × 19 × 18 cm.",
        lead="İki kat, her fırçaya bir cep. Makyajın ayakta, düzenli ve kuru; valizde de banyoda da biçimini korur.",
        features=["İki kat; her katın kendi çift başlı fermuarı var", "Üst kapakta büyük fırçalar için altı yatay cep",
                  "Alt katın kapağında fırçaların dik durduğu altı cep", "Su geçirmez kumaş, silinebilir su geçirmez astar",
                  "Sert taban: ayakta durur, çökmez", "Çıkarılabilir fermuarlı şeffaf mini kese"],
        specs=[("Ölçü", "24 × 19 × 18 cm (en × derinlik × yükseklik)"), ("Dış yüz", "Su geçirmez kaplamalı polyester, ton sür ton biye"),
               ("İç", "Silinebilir su geçirmez astar, açık krem"), ("Donanım", "Açık altın fermuar başlıkları"), ("Renk", "Pudra")],
        material="Su geçirmez kaplamalı polyester",
        gallery=None, pattern="[0-9]*_makyaj_*.png",
        alts={k: f"Seyahat Makyaj Çantası, {v}" for k, v in {
            "on": "önden görünüm", "ic": "iki katı da açık; fırçalar ceplerinde", "banyo": "banyo tezgâhında",
            "arka": "arkadan görünüm", "yan": "yandan görünüm", "firca": "alt katın kapağında dik fırça cepleri", "fermuar": "çift başlı fermuar yakından",
            "su": "su damlaları kumaştan akıyor", "valiz": "valizin içinde", "kese": "çıkarılabilir şeffaf kese",
            "otel": "otel banyosunda elde", "canta": "günlük çantanın içinde", "bos": "içi boş", "dolu": "içi dolu", "acik": "iki fermuarı da açık"}.items()},
        compare=("14_makyaj_dolu", "13_makyaj_bos"),
        inside="Kaydırıp bak. Büyük fırçalar üst kapakta yatay, küçükler alt katta dik; makyaj iki katta düzenli.",
    ),
    dict(
        id="luna-lux", folder="luna-lux", nav="Anne bebek", name="Luna Lux", type="Anne bebek sırt çantası",
        meta="Luna Lux: kum rengi mat vegan deri anne bebek sırt çantası. Öne açılan kapak, iki termal biberon gözü, alt açma pedi ve puset askıları. 40 × 30 × 17 cm.",
        lead="Kum rengi mat vegan deri bir sırt çantası. Kapağı öne açılır; aradığın her şey gözünün önünde.",
        features=["Öne açılan kapak, açık renk imza astar", "Önde fermuarlı cep: iki termal biberon gözü ve telefon gözü",
                  "İki açık yan cep, gizli powerbank cebi", "Süngerli sırt, valiz geçişi, çıkarılabilir askılar",
                  "Alt açma pedi, kirli çantası ve puset askıları"],
        specs=[("Ölçü", "40 × 30 × 17 cm (boy × en × derinlik)"), ("Dış yüz", LUX_FACE), ("İç", "Açık renk imza astar"),
               ("Donanım", METAL), ("Renk", "Kum")],
        gallery=pack("Luna Lux") + [
            ("c3-nursery", "Bebek odasında meşe bankın üzerinde Luna Lux"), ("c2-interior", "Kapağı öne açılmış Luna Lux'un düzenli içi"),
            ("c2-bottle", "Ön cepteki iki termal biberon gözü"), ("c2-set", "Luna Lux ve seti: alt açma pedi, puset askıları, küçük çanta, torba"),
            ("c3-hallway", "Antrede traverten konsolun üzerinde Luna Lux"), ("c4-street", "Sırtında Luna Lux ile bebeğini taşıyan bir anne"),
            ("c4-changing", "Alt açma pedinde bebeğinin bezini değiştiren bir anne"), ("c4-pram", "Puset askılarıyla bebek arabasına asılı Luna Lux")],
        compare=("c5-full", "c5-empty"),
        inside="Kaydırıp bak. Biberon, bez, mendil, emzik, anahtar: her birinin kendi gözü var.",
    ),
]
