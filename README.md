# ig-assets
Aset gambar konten Instagram @adamalfarisihehe (carousel AI harian).

- `tools/style-v3/` — **STYLE DEFAULT sejak 2026-12-01** (template HTML 8 slide + README aturan). Render: `python3 tools/render_html.py <folder>`
- `tools/template_build.py` — (lama)  — template desain carousel (gelap + neon biru, 1080x1350, Playwright + Chrome)
- `<YYYY-MM-DD>-<slug>/01.jpg ... NN.jpg` — slide tiap postingan
- `log.md` — daftar topik yang sudah diposting (untuk cegah topik dobel)
- `tools/build_photo_hook.py` — contoh carousel dengan slide 1 berfoto (foto full di atas, gradasi gelap, judul Anton + kotak highlight biru). Jalankan: `python3 tools/build_photo_hook.py <folder_output>`
- `photos/` — stok foto untuk slide 1 (isi sendiri; nama file = deskripsi isi foto)
