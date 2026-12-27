"""Spacehugo Pets: the single product and its colours.
Photos: ~/dev/spacehugo/photos/carrier-v3/<file>.png (corrected construction, 2026-12-27)."""

CARRIER = dict(
    name="The Hugo Carrier",
    type="Köpek taşıma çantası",
    price="14.900 TL",
    size="50 × 30 × 30 cm",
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
