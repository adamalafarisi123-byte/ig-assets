"""Carousel 2026-12-07 etsy-latih-ai (style v3). Tulis 01-08.html lalu render."""
import os, subprocess, sys
OUT = os.path.join(os.path.dirname(__file__), '..', '2026-12-07-etsy-latih-ai')
os.makedirs(OUT, exist_ok=True)
T = 8
HL = ('<span style="background: #2F6BFF; color: #FFFFFF; font-family: Inter, sans-serif; font-weight: 900; '
      'text-transform: uppercase; letter-spacing: -0.04em; padding: 2px 18px 6px; border-radius: 10px; '
      'box-shadow: inset 0 3px 0 rgba(255,255,255,0.22), inset 0 -4px 0 rgba(0,0,0,0.18); '
      'text-shadow: 0 3px 8px rgba(0,0,0,0.35); -webkit-box-decoration-break: clone; box-decoration-break: clone">{}</span>')
def hl(t): return HL.format(t)
HEAD = '''<!doctype html><html lang="id"><head><meta charset="utf-8"><title>Slide</title>
<style>body{margin:0}</style></head><body>'''
def page(n, inner, foot_left='', gap=48):
    left = f'<span style="color: #8A90A0; font-size: 24px; font-weight: 500">{foot_left}</span>' if foot_left else '<span></span>'
    geser = '' if n == T else '<span style="font-size: 28px; font-weight: 600">Geser <span style="color: #2F6BFF">→</span></span>'
    return HEAD + f'''<div style="width: 1080px; height: 1350px; box-sizing: border-box; padding: 88px 96px; background: #0A0B10; color: #F4F5F8; font-family: Inter, sans-serif; display: flex; flex-direction: column; overflow: hidden">
<div style="display: flex; justify-content: space-between; align-items: center; font-size: 26px; font-weight: 500; color: #8A90A0"><span>{n:02d} / {T:02d}</span><span>@adamalfarisihehe</span></div>
<div style="flex-grow: 1; display: flex; flex-direction: column; justify-content: center; gap: {gap}px">{inner}</div>
<div style="display: flex; justify-content: space-between; align-items: center">{left}{geser}</div>
</div></body></html>'''
def h2(t, size=88): return f'<h2 style="margin: 0; font-size: {size}px; line-height: 1.15; font-weight: 900; letter-spacing: -0.035em">{t}</h2>'
def p(t, size=36, color='#D5D8E0', w=400): return f'<p style="margin: 0; font-size: {size}px; line-height: 1.45; color: {color}; font-weight: {w}">{t}</p>'
def quote(t, who, size=50): return f'<div style="display: flex; flex-direction: column; gap: 12px"><p style="margin: 0; font-family: Lora, serif; font-style: italic; font-size: {size}px; line-height: 1.2">{t}</p><span style="font-size: 26px; color: #8A90A0">{who}</span></div>'
def row(k, v): return f'''<div style="display: flex; gap: 32px; align-items: flex-start; background: #12141B; border: 1px solid #23262F; border-radius: 20px; padding: 30px 34px"><span style="font-size: 30px; font-weight: 800; color: #2F6BFF; min-width: 40px; white-space: nowrap; flex-shrink: 0">{k}</span><span style="font-size: 33px; line-height: 1.4; color: #D5D8E0">{v}</span></div>'''
def card(label, big, sub='', main=False, size=72):
    b = '2px solid #2F6BFF' if main else '1px solid #23262F'; c = '#2F6BFF' if main else '#F4F5F8'
    s = f'<span style="font-size: 28px; color: #A9AEBB; line-height: 1.35">{sub}</span>' if sub else ''
    return f'''<div style="background: #12141B; border: {b}; border-radius: 24px; padding: 36px 36px; display: flex; flex-direction: column; gap: 12px"><span style="font-size: 25px; font-weight: 600; color: #8A90A0; letter-spacing: 0.06em">{label}</span><span style="font-size: {size}px; line-height: 1.05; font-weight: 900; letter-spacing: -0.03em; color: {c}">{big}</span>{s}</div>'''
def lesson(n, a, b): return f'''<div style="display: flex; gap: 28px; align-items: flex-start; background: #12141B; border: 1px solid #23262F; border-radius: 20px; padding: 32px 34px"><span style="font-size: 44px; font-weight: 900; color: #2F6BFF; line-height: 1.1">{n}</span><div style="display: flex; flex-direction: column; gap: 8px"><span style="font-size: 34px; font-weight: 800; line-height: 1.25">{a}</span><span style="font-size: 28px; line-height: 1.4; color: #A9AEBB">{b}</span></div></div>'''

PHOTO = sys.argv[1] if len(sys.argv) > 1 else None
if PHOTO:
    photo_html = f'<img src="{PHOTO}" alt="" style="width: 1080px; height: 520px; object-fit: cover; object-position: center 40%; display: block">'
else:
    photo_html = '<div style="width: 1080px; height: 520px; background: #2A2D36; display: flex; align-items: center; justify-content: center; font-size: 40px; font-weight: 800; letter-spacing: 0.14em; color: #6B7080">FOTO MENYUSUL</div>'

s = {}
s[1] = HEAD + f'''<div style="width: 1080px; height: 1350px; box-sizing: border-box; background: #0A0B10; color: #F4F5F8; font-family: Inter, sans-serif; display: flex; flex-direction: column; overflow: hidden; position: relative">
<div style="position: relative; width: 1080px; height: 640px; flex-shrink: 0">{photo_html}
<div style="position: absolute; left: 0; right: 0; top: 240px; height: 281px; background: linear-gradient(to bottom, rgba(10,11,16,0), #0A0B10)"></div>
<div style="position: absolute; top: 64px; left: 80px; right: 80px; display: flex; justify-content: space-between; align-items: center; font-size: 30px; font-weight: 600; color: #FFFFFF">
<span style="background: rgba(10,11,16,0.6); padding: 8px 16px; border-radius: 8px">01 / {T:02d}</span><span style="background: rgba(10,11,16,0.6); padding: 8px 16px; border-radius: 8px">@adamalfarisihehe</span></div></div>
<div style="flex-grow: 1; margin-top: -90px; position: relative; padding: 0 80px 64px; display: flex; flex-direction: column; gap: 26px">
<div style="align-self: flex-start; font-size: 30px; font-weight: 700; letter-spacing: 0.12em; color: #FFFFFF; background: #0A0B10; border: 2px solid #2F6BFF; border-radius: 999px; padding: 10px 24px">AI × UMKM · ETSY</div>
<h1 style="margin: 0; font-size: 94px; line-height: 1.22; font-weight: 900; letter-spacing: -0.035em">Seller Etsy kompak tutup toko, {hl("gara‑gara&nbsp;AI")}</h1>
<p style="margin: 0; font-size: 40px; line-height: 1.35; color: #D5D8E0; max-width: 920px">Mulai 16 Desember, foto produk mereka boleh dipakai buat latih AI.</p>
<div style="flex-grow: 1"></div>
<div style="display: flex; justify-content: space-between; align-items: center; font-size: 34px; font-weight: 600"><span style="color: #8A90A0">Pas lagi musim Natal</span><span>Geser <span style="color: #2F6BFF">→</span></span></div>
</div></div></body></html>'''

s[2] = page(2, h2(f'Isi aturan barunya {hl("singkatnya gini.")}') +
  '<div style="display: flex; flex-direction: column; gap: 20px">' +
  row('1', 'Etsy dan <b style="color:#fff">partner pihak ketiganya</b> boleh pakai konten seller buat melatih &amp; mengembangkan AI.') +
  row('2', 'Yang kena: foto produk, deskripsi, sampai nama toko.') +
  row('3', 'Termasuk konten lama yang di-upload <b style="color:#fff">sebelum</b> aturan ini berlaku.') +
  '</div>' + p('Etsy itu marketplace barang handmade. Yang dijual ya hasil karya sendiri.', 34, '#A9AEBB'))

s[3] = page(3, h2(f'Masalahnya: {hl("gak bisa ditarik.")}') +
  '<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 24px">' +
  card('MULAI BERLAKU', '16 Des', '2026') + card('SIFAT LISENSINYA', 'Selamanya', '“perpetual &amp; irrevocable”', main=True, size=64) + '</div>' +
  card('TOMBOL OPT-OUT KHUSUS LATIH AI', 'Gak jelas ada', 'Menurut analisis TheStreet atas kebijakan privasi Etsy', size=64) +
  p('Sekali karyamu masuk ke data latih model, praktis gak ada cara buat narik lagi.', 34), foot_left='Sumber: TheStreet, AiLookout')

s[4] = page(4, '<span style="font-size: 26px; font-weight: 600; letter-spacing: 0.12em; color: #2F6BFF">CERITA DARI SELLER</span>' +
  h2(f'13 tahun jualan, {hl("dihapus semua.")}') +
  p('Satu seller alat tulis dengan 67.000 penjualan milih hapus tokonya. Studio Cognitive Surplus juga tutup setelah 13 tahun.', 36) +
  quote('“Karya saya bukan bahan bakar gratis buat bisnis AI slop.”', 'Postingan seorang seller Etsy (diterjemahkan)'), gap=44, foot_left='Sumber: The Guardian, NYT via TheStreet')

s[5] = page(5, '<span style="font-size: 26px; font-weight: 800; letter-spacing: 0.12em; color: #2F6BFF">PLOT TWIST</span>' +
  h2(f'Etsy sebelumnya justru {hl("anti-AI.")}') +
  '<div style="display: flex; flex-direction: column; gap: 20px">' +
  row('22&nbsp;Okt', 'Etsy bikin aturan foto tanpa edit, biar seller bisa buktiin karyanya buatan manusia.') +
  row('+4 hari', 'Terbit aturan baru yang ngizinin karya itu dipakai buat latih AI.') + '</div>' +
  p('Wajar kalau banyak seller ngerasa dikhianati, apalagi waktunya mepet musim belanja Natal.', 34, '#A9AEBB'), gap=44, foot_left='Sumber: TheStreet')

s[6] = page(6, h2(f'Jawaban {hl("Etsy?")}') +
  quote('“Kami seharusnya lebih banyak menjelaskan.”', 'James Ossman, VP Customer Operations Etsy, ke NYT (diterjemahkan)', 52) +
  card('KLAIM ETSY', 'Gak latih AI buat niru karya seller', 'Katanya buat alat bantu seller, iklan, dan deteksi penipuan.', size=46) +
  p('Tapi batasan “gak buat niru” itu <b style="color:#fff">gak tertulis</b> di aturan resminya.', 34), gap=44, foot_left='Sumber: NYT via TheStreet, AiLookout')

s[7] = page(7, h2(f'3 pelajaran buat {hl("kamu yang jualan online.")}', 76) +
  '<div style="display: flex; flex-direction: column; gap: 20px">' +
  lesson('01', 'Baca aturan platform, minimal sekali.', 'Cari kata “AI”, “license”, “train”. Biasanya diumpetin di situ.') +
  lesson('02', 'Jangan cuma numpang di satu lapak.', 'Punya IG, WA katalog, atau website sendiri sebagai rumah utama.') +
  lesson('03', 'Upload secukupnya.', 'Pakai watermark dan simpan file resolusi asli di tempatmu sendiri.') +
  '</div>', gap=44)

s[8] = page(8, h2(f'Kalau marketplace-mu bikin aturan gini, {hl("bertahan atau cabut?")}', 84) +
  p('Tulis BERTAHAN atau CABUT di kolom komentar, plus alasannya.', 38) +
  '''<div style="background: #2F6BFF; border-radius: 28px; padding: 44px 44px; display: flex; flex-direction: column; gap: 12px"><span style="font-size: 30px; font-weight: 600; color: #DCE6FF">Mau update AI, tech &amp; finance tiap hari?</span><span style="font-size: 58px; font-weight: 900; letter-spacing: -0.02em; color: #FFFFFF">Follow @adamalfarisihehe</span></div>''' +
  '<span style="font-size: 30px; font-weight: 600; color: #A9AEBB">Simpan post ini &amp; kirim ke temen yang jualan online.</span>',
  foot_left='Sumber: The Guardian, NYT, TheStreet, AiLookout, Birmingham Mail')

for n, h in s.items():
    open(os.path.join(OUT, f'{n:02d}.html'), 'w').write(h)
subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), 'render_html.py'), OUT], check=True)
