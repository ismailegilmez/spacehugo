# Spacehugo web sitesi

Statik site. Sunucu, veritabanı, çerez ya da dış servis yok; `docs/` klasörü olduğu gibi herhangi bir statik barındırmaya yüklenir.

## Güncelleme

1. `src/config.json` → bağlantılar ve şirket bilgileri (Trendyol ürün linkleri, Instagram, e-posta, şirket unvanı/adresi).
2. `src/products.py` → ürün metinleri, renkler, ölçüler, fotoğraf listesi.
3. Fotoğraflar `~/dev/spacehugo/photos/<ürün>/<çekim>.png` adıyla durur; build onları küçültüp `docs/img`'ye koyar.
4. `cd src && python3 build.py` → `docs/` yeniden üretilir. Boş kalan zorunlu alanlar `WARN` satırı olarak yazılır.

Stil: `src/site.css` (renkler ve yazı tipleri marka kitabındaki tokenlarla aynı). Yazı tipleri (Cormorant Garamond, Jost; SIL Open Font License) `docs/fonts` içinde, siteyle birlikte sunulur.

## Yayın

Site GitHub Pages'te, `main` dalının `docs/` klasöründen yayınlanır: https://ismailegilmez.github.io/spacehugo/
`build.py` çalıştırıp `docs/` değişikliklerini `main`'e göndermek siteyi bir iki dakikada günceller.

## Sahibin yapacakları

1. `spacehugo.com` alan adını satın al (2026-12-12'de boştu), repo ayarlarında Pages → Custom domain olarak gir, `config.json` içindeki `base_url`'i değiştir.
2. `config.json` içindeki `email` ve şirket alanlarını doldur; Trendyol mağazası açılınca ürün linklerini gir.
3. Google Search Console'a alan adını ekle ve `sitemap.xml`'i gönder.
4. KVKK metnini şirket bilgileri girildikten sonra bir hukukçuya kontrol ettir.
