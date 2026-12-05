# İVEDİLİKLE içerik deposu

Acil tıp cep uygulaması İVEDİLİKLE'nin içeriği ve kaynak kodu. Uygulama `content/` klasörünü açılışta ve 15 dakikada bir okur.

- `content/index.json`: bölümler, konu ve ilaç listesi, değişiklik kaydı (`changelog`).
- `content/topics/<id>.json`: konu veya ilaç sayfası.
- Bir sayfayı güncellemek için: dosyayı düzenle, `version` değerini artır, `index.json` içindeki aynı sayıyı güncelle (`araclar/sync_index.py`), `changelog`'a yeni kayıt ekle. Uygulama bildirim gösterir.
- `uygulama/`: Android kabuk (Java + WebView) ve arayüz (`www/`). Derleme: `uygulama/build.sh <sürüm> <kod> <içerik adresi>`.

Kişisel çalışma notlarıdır, klinik karar desteği değildir.
