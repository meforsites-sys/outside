# outside
## بناء APK (GitHub Actions)
- يوجد workflow جاهز `.github/workflows/android.yml` (Capacitor، مصدر الويب هو مجلد `assets/`) يبني `app-debug.apk` عند كل push إلى `main` ويرفعه كـ Artifact باسم `outside-APK`.
- التشغيل اليدوي: تبويب Actions ← Build Android APK ← Run workflow.
- `preview.html` نسخة معاينة بملف واحد للاطّلاع دون تثبيت.
