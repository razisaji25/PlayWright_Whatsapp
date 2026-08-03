# playwright-whatsapp

Automasi WhatsApp Web menggunakan Playwright.

## Setup

```bash
uv sync
uv run playwright install chromium
```

## Menjalankan

```bash
uv run python -m app.main
```

Saat pertama kali dijalankan, scan QR code di jendela browser yang terbuka.
Session login disimpan sebagai profile browser persisten di
`state/browser_profile/` sehingga run berikutnya tidak perlu scan QR lagi
(selama session belum expired/logout).

## Download laporan #HourlyReport

```bash
uv run python -m app.download_report
```

Mencari gambar terbaru dengan caption `#HourlyReport` di grup WhatsApp yang
dikonfigurasi (`app/config.py` -> `GROUP_SITE_CODES`), menyimpannya ke
`downloads/` dengan format nama `yyyyMMddS{1|2}_SITE` (S1: 06.30-18.00,
S2: 18.00-06.30, berdasarkan waktu pesan), lalu mengunggahnya ke folder
Google Drive yang dikonfigurasi (`app/config.py` -> `GDRIVE_FOLDER_ID`).

Setup Google Drive (sekali saja):
1. Buat OAuth Client ID (tipe Desktop app) di Google Cloud Console, simpan
   sebagai `state/oauth.json`.
2. Jalankan sekali; browser akan terbuka untuk login & izin akses Drive.
   Token hasil login disimpan di `state/gdrive_token.json` untuk run
   berikutnya.
