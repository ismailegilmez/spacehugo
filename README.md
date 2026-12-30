# Spacehugo web sitesi

Statik site. Sunucu, veritabanı, çerez ya da dış servis yok; `docs/` klasörü olduğu gibi herhangi bir statik barındırmaya yüklenir.

## Güncelleme

Dört çanta: ana sayfa (`index.html`) dördünü gösterir; her birinin kendi sayfası var (`urun-orbit-lux`, `urun-ilac`, `urun-luna-lux`, `urun-hugo-carrier`). Sitede fiyat yazmaz.

1. `src/config.json` → Instagram, Facebook, e-posta.
2. `src/products.py` → ürün metinleri, ölçüler ve fotoğraf listeleri. The Hugo Carrier sayfasının metni `src/build.py` içinde.
3. Fotoğraflar `~/dev/spacehugo/photos/` altında: `carrier-v3`/`carrier-v4`, `orbit-lux`, `luna-lux`, `ilac`. İlaç çantasında klasördeki bütün `NN_ilac_*.png` dosyaları galeriye girer; yeni fotoğraf gelince yeniden build yeter.
4. `cd src && python3 build.py` → `docs/` yeniden üretilir. KVKK metni `docs/kvkk.html` içindeki `<article>`'da elle tutulur; build metni korur, sayfanın çerçevesini yeniler.
5. Kalkan modellerin adresleri ana sayfaya, `pets.html` The Hugo Carrier sayfasına yönlenir.

Stil: `src/site.css` (renkler ve yazı tipleri marka kitabındaki tokenlarla aynı). Yazı tipleri (Cormorant Garamond, Jost; SIL Open Font License) `docs/fonts` içinde, siteyle birlikte sunulur.

## Yayın

Site GitHub Pages'te, `main` dalının `docs/` klasöründen yayınlanır: https://ismailegilmez.github.io/spacehugo/
`build.py` çalıştırıp `docs/` değişikliklerini `main`'e göndermek siteyi bir iki dakikada günceller.

## Sahibin yapacakları

1. `spacehugo.com` alan adını satın al (2026-12-12'de boştu), repo ayarlarında Pages → Custom domain olarak gir, `config.json` içindeki `base_url`'i değiştir.
2. `config.json` içindeki `email` ve şirket alanlarını doldur; Trendyol mağazası açılınca ürün linklerini gir.
3. Google Search Console'a alan adını ekle ve `sitemap.xml`'i gönder.
4. KVKK metnini şirket bilgileri girildikten sonra bir hukukçuya kontrol ettir.
