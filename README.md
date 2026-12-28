# Kargo Simülatör · iOS uygulaması

M.E Kargo'nun aktarma merkezinde paket ayırma, kamyon yükleme ve Türkiye geneline şube açma oyunu.
Oyunun web sürümü Capacitor ile iPhone uygulamasına paketlenir. Mac gerekmez; derlemeyi GitHub Actions'ın macOS makineleri yapar.

- `oyun/index.html` · oyunun kaynağı (tek dosya, tarayıcıda da açılır).
- `www/` · uygulamanın içindeki oyun. `python3 scripts/build_www.py` ile `oyun/index.html`'den üretilir, elle düzenlenmez. Yazı tipleri `www/fonts` içinde, oyun internetsiz açılır.
- `ios-config.json` · paket kimliği (`com.yaylacigames.kargosimulator`), görünen ad ve sürüm.
- `scripts/configure.py` · Info.plist, yalnızca iPhone + dikey ekran, ikon ve açılış ekranı.
- `scripts/asc_sign.py` · CI için geçici App Store imzası; paket kimliği yoksa oluşturur.
- `res/` · ikon (`icon-1024.png`, kaynağı `ikon-kaynak.html`) ve açılış ekranı.

## Derleme
- `main`e her gönderimde imzasız simülatör derlemesi yapılır (derleniyor mu kontrolü).
- **Actions → Hazırlık → Run workflow** anahtarları kontrol eder ve paket kimliğini oluşturur.
- **Actions → iOS → Run workflow** imzalı derler ve TestFlight'a yükler.
- Gereken secrets: `APPLE_TEAM_ID`, `ASC_KEY_ID`, `ASC_ISSUER_ID`, `ASC_KEY_P8` (App Store Connect API anahtarı, Admin rolü).

## Reklam
İlk sürüm reklamsız. Reklam, yayından sonra eklenecek.
