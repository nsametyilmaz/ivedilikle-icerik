# İVEDİLİKLE içerik deposu

Acil tıp cep uygulaması İVEDİLİKLE'nin içeriği ve kaynak kodu. Uygulama `content/` klasörünü açılışta ve 15 dakikada bir okur.

- `content/index.json`: bölümler, konu ve ilaç listesi, değişiklik kaydı (`changelog`).
- `content/topics/<id>.json`: konu veya ilaç sayfası.
- Bir sayfayı güncellemek için: dosyayı düzenle, `version` değerini artır, `index.json` içindeki aynı sayıyı güncelle (`araclar/sync_index.py`), `changelog`'a yeni kayıt ekle. Uygulama bildirim gösterir.
- Yeni içerik `yazim/<bölüm>.py` dosyalarında `araclar/yazim.py` yardımcılarıyla yazılır; `python3 araclar/derle.py` JSON'ları üretir, değişen konunun sürümünü artırır ve `changelog`'a kayıt ekler.
- `uygulama/`: Android kabuk (Java + WebView) ve arayüz (`www/`). Derleme: `uygulama/build.sh <sürüm> <kod> <içerik adresi>`.

## Uygulamayı indirme

En son sürüm: [IVEDILIKLE-son.apk](https://github.com/nsametyilmaz/ivedilikle-icerik/raw/main/surumler/IVEDILIKLE-son.apk). Kurulu uygulama yeni sürümleri kendisi bulur ve "Güncelle" düğmesi gösterir.

Yeni sürüm yayınlamak için: `uygulama/build.sh <sürüm> <kod> <içerik adresi>` ile derle, APK'yı `surumler/` altına koy, `IVEDILIKLE-son.apk`'yı güncelle ve `content/app.json` içindeki `versionCode`, `versionName`, `url` alanlarını değiştir.

Kişisel çalışma notlarıdır, klinik karar desteği değildir.
