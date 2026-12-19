# Qarina site (qarina.devandrepair.com)
Static site, 3 languages (en at `/`, fr at `/fr/`, ar at `/ar/`) x home, pro, privacy.
Build: `python3 build.py` writes `dist/` (commit it). Host `dist/` on Cloudflare Pages.
Flags at the top of `build.py`: `LIVE_STORES` + `APP_STORE`/`PLAY_STORE` (store buttons, after the listings are live), `PRO_STORE_LIVE` (Pro buy button, after devandrepair.com/store/qarina is live).
Screenshots come from `../media/screenshots/android/raw/android-phone/<lang>/` (resized to `img/`). Arabic and French copy needs native review. Check the privacy text against the app before launch.
