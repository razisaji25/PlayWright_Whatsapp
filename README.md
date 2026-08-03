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
Session login akan disimpan ke `state/storage_state.json` sehingga run
berikutnya tidak perlu scan QR lagi (selama session belum expired).
