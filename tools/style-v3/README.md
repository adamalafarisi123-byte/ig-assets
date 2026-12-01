# Style v3 — DEFAULT carousel harian (mulai 2026-12-01)

Referensi lengkap: carousel `2026-12-01-softbank-nyesel-nvda` (8 slide). File `01.html`–`08.html` di folder ini = template siap pakai: salin ke folder baru, ganti teks/angka/foto, render pakai `python3 tools/render_html.py <folder>`.

## Aturan visual
- 1080x1350, background `#0A0B10`, font Inter (Black 900 judul, 400–600 body), padding 88px 96px.
- Header: `NN / TT` kiri, `@adamalfarisihehe` kanan (abu `#8A90A0`, 26px).
- Judul: Inter Black putih, letter-spacing -0.035em, line-height 1.15.
- **Highlight (WAJIB)**: frasa kunci UPPERCASE, Inter Black, teks putih, kotak biru solid `#2F6BFF`, radius 10px, padding `2px 18px 6px`, efek 3D: `box-shadow: inset 0 3px 0 rgba(255,255,255,.22), inset 0 -4px 0 rgba(0,0,0,.18)`, `text-shadow: 0 3px 8px rgba(0,0,0,.35)`, `box-decoration-break: clone` (tiap baris punya kotak sendiri). Bukan serif italic lagi.
- Body abu `#A9AEBB` / `#D5D8E0`, 32–38px.
- Kartu: bg `#12141B`, border 1px `#23262F` (kartu utama: border 2px biru), radius 20–28px. Angka besar Inter Black, biru untuk angka kunci.
- Kutipan: serif italic (Lora italic), atribusi kecil abu di bawahnya.
- Footer: "Geser →" kanan bawah (panah biru); keterangan/sumber kecil abu kiri bawah.
- Tanpa emoji, tanpa glow neon/grid.

## Slide 1 (foto)
Foto full-bleed di atas (tinggi ~715px area, foto 600px, object-fit cover), gradasi ke `#0A0B10` di bawah; counter & handle di atas foto pakai kotak gelap transparan. Di bawahnya (naik -90px menimpa gradasi): pill outline biru "CERITA … · $TICKER" / label topik, judul Inter Black 72–80px dengan highlight biru uppercase di akhir, subjudul abu 30px, footer kiri tagline + "Geser →" kanan.

## Slide terakhir (CTA)
Judul pertanyaan + highlight, ajakan komen, kotak biru solid "Follow @adamalfarisihehe", baris "Simpan post ini & kirim ke temen…", sumber kecil di bawah.

## Struktur isi (contoh)
Hook (foto) → konteks/tokoh → fakta 1 (kartu angka) → plot twist (angka besar + kutipan) → momen/cerita → fakta 2 → 3 pelajaran bernomor 01–03 + disclaimer → CTA.
