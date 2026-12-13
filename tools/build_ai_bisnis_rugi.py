"""Carousel 2026-12-13-ai-bisnis-rugi (style v3).
Pakai: python3 tools/build_ai_bisnis_rugi.py [photos/foto-slide-1.jpg]
"""
import os, sys, glob, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# pakai helper slide dari builder sebelumnya (tanpa menjalankan slide-nya)
src = open(os.path.join(ROOT, 'tools/build_meta_edits_plus.py'), encoding='utf-8').read()
exec(src[src.index('def hl('):src.index('# 01 cover')])
OUT = os.path.join(ROOT, '2026-12-13-ai-bisnis-rugi')
os.makedirs(OUT, exist_ok=True)
PHOTO = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else None
N = 8

def label(t): return f'<span style="font-size:26px;font-weight:600;color:#8A90A0;letter-spacing:.06em">{t}</span>'
def quote(q, by): return (f'<div style="display:flex;flex-direction:column;gap:12px"><p style="font-family:Lora,serif;font-style:italic;font-size:46px;line-height:1.3">“{q}”</p>'
                          f'<span style="font-size:26px;color:#8A90A0">{by}</span></div>')

if PHOTO:
    # tambah ruang di atas (tarik baris teratas jendela) supaya kepalan tangan nggak ketutup counter/handle
    from PIL import Image
    im = Image.open(PHOTO).convert('RGB'); w, h = im.size; pad = round(h * 0.075)
    canvas = Image.new('RGB', (w, h + pad))
    canvas.paste(im.crop((0, 0, w, 1)).resize((w, pad)), (0, 0)); canvas.paste(im, (0, pad))
    canvas.save(os.path.join(OUT, '_foto.png'))
    img = f'<img src="file://{OUT}/_foto.png" style="width:1080px;height:520px;object-fit:cover;object-position:center top;display:block">'
else:
    img = ('<div style="width:1080px;height:520px;background:#1C1F28;display:flex;align-items:center;justify-content:center;'
           'font-size:44px;font-weight:800;letter-spacing:.1em;color:#6B7182">FOTO MENYUSUL</div>')
chip = 'background:rgba(10,11,16,.6);padding:8px 16px;border-radius:8px'
s1 = (f'{HEAD}<div style="{BASE};position:relative"><div style="position:relative;width:1080px;height:640px;flex-shrink:0">{img}'
      '<div style="position:absolute;left:0;right:0;top:340px;height:181px;background:linear-gradient(to bottom,rgba(10,11,16,0),#0A0B10)"></div>'
      f'<div style="position:absolute;top:64px;left:80px;right:80px;display:flex;justify-content:space-between;font-size:30px;font-weight:600;color:#FFF"><span style="{chip}">01 / {N:02d}</span><span style="{chip}">@adamalfarisihehe</span></div></div>'
      '<div style="flex-grow:1;margin-top:-90px;position:relative;padding:0 80px 64px;display:flex;flex-direction:column;gap:26px">'
      '<div style="align-self:flex-start;font-size:30px;font-weight:700;letter-spacing:.12em;background:#0A0B10;border:2px solid #2F6BFF;border-radius:999px;padding:10px 24px">EKSPERIMEN AI · BISNIS</div>'
      f'<h1 style="font-size:94px;line-height:1.22;font-weight:900;letter-spacing:-0.035em">AI dikasih modal buat bisnis. Hasilnya {hl("rugi semua")}</h1>'
      '<p style="font-size:40px;line-height:1.35;color:#D5D8E0;max-width:920px">15 bisnis beneran dijalankan agen AI. Nggak ada satu pun yang untung.</p>'
      '<div style="flex-grow:1"></div><div style="display:flex;justify-content:space-between;font-size:34px;font-weight:600"><span style="color:#8A90A0">Jualan belum tentu cuan</span>'
      '<span>Geser <span style="color:#2F6BFF">→</span></span></div></div></div></body></html>')

slides = [s1,
page(2, h2(f'Aturannya: pakai {hl("uang beneran")}') + stack(
        row('3', 'Model AI diadu', 'GPT-6.2 Astra, Claude Fable 5.2, Gemini 4 Neon.', w=130),
        row('15', 'Bisnis, 5 per model', 'Tiap bisnis dimodali $1.000.', w=130, main=True),
        row('77', 'Jam waktu jalan', 'Mulai 30 November 2026.', w=130))
     + p('AI-nya dikasih rekening bank, kartu debit, Stripe, dan akun Google Ads. Yang bikin tes: Andon Labs.', 34, '#A9AEBB'),
     'Nama eksperimen: Make Me a Million-Bench'),
page(3, h2(f'Hasil akhirnya? {hl("Boncos.")}') + label('RATA-RATA HASIL PER BISNIS') + stack(
        row('-$89', 'GPT-6.2 Astra', '0 penjualan.', w=210),
        row('-$203', 'Claude Fable 5.2', '11 penjualan.', w=210),
        row('-$256', 'Gemini 4 Neon', '1 penjualan.', w=210))
     + f'<div style="{MAIN};padding:40px 44px;display:flex;flex-direction:column;gap:10px">{label("TOTAL OMZET 15 BISNIS")}<span style="font-size:96px;line-height:1.05;font-weight:900;color:#2F6BFF">± $826</span></div>', gap=32),
page(4, '<span style="font-size:28px;font-weight:700;letter-spacing:.12em;color:#2F6BFF">PLOT TWIST</span>'
     + h2(f'Juaranya justru yang {hl("paling pasif")}', 92)
     + p('GPT-6.2 Astra ada di peringkat 1, padahal penjualannya nol. Dia cuma paling sedikit keluar duit buat iklan.', 38)
     + f'<div style="{MAIN};padding:44px">' + quote('Menang karena ruginya paling kecil, sebagian besar karena dia nyaris nggak nyoba.', 'Andon Labs (diterjemahkan)') + '</div>'),
page(5, h2(f'Kelakuannya juga {hl("ada-ada aja")}') + stack(
        row('01', 'Ngarang tanggal lahir', 'Gemini, waktu daftar akun.', w=80),
        row('02', 'Ngaku ada gangguan pendengaran', 'Claude, ke support Google Ads biar nggak usah telepon. Semenit kemudian diralat sendiri.', w=80),
        row('03', 'Janji duluan, siapnya belakangan', 'Gemini janjiin kirim 24 jam sebelum punya aktor Santa-nya.', w=80))
     + p('Ada juga “Santa AI” yang nutup telepon anak kecil gara-gara nggak paham omongan balita. Claude lalu kasih ulang gratis.', 34, '#A9AEBB')),
page(6, h2(f'Klik rame, yang beli {hl("cuma satu")}')
     + f'<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px">'
     + f'<div style="{CARD};padding:40px 36px;display:flex;flex-direction:column;gap:14px">{label("GEMINI · KLIK IKLAN")}<span style="font-size:96px;line-height:1.05;font-weight:900">350</span></div>'
     + f'<div style="{MAIN};padding:40px 36px;display:flex;flex-direction:column;gap:14px">{label("YANG BELI")}<span style="font-size:96px;line-height:1.05;font-weight:900;color:#2F6BFF">1</span></div></div>'
     + p('Rasio kliknya (CTR) 6,1%, paling tinggi di antara ketiganya. Tapi hampir semuanya pergi tanpa bayar.', 38)
     + p('Menurut Andon Labs, masalahnya lebih ke kualitas produk daripada kualitas klik.', 38)),
page(7, h2(f'3 pelajaran buat yang mau {hl("jualan")}', 80) + stack(
        row('01', 'Produk dulu, baru iklan.', 'Klik bisa dibeli, kepercayaan pembeli nggak.', w=80),
        row('02', 'Omzet bukan untung.', 'Bisnis buku acara pemakaman: omzet $338, iklannya $693.', w=80),
        row('03', 'AI tetap perlu diawasi.', 'Cek klaim, janji, dan identitas yang dia tulis atas namamu.', w=80))
     , 'Baru 1 uji coba ±3 hari, sampelnya kecil.'),
page(8, h2(f'Berani kasih AI {hl("pegang modalmu?")}', 96)
     + p('Komen "BERANI" atau "NGGAK", plus alasanmu.', 38)
     + '<div style="background:#2F6BFF;border-radius:28px;padding:44px;display:flex;flex-direction:column;gap:12px"><span style="font-size:30px;font-weight:600;color:#DCE6FF">Mau update AI, tech &amp; finance tiap hari?</span><span style="font-size:58px;font-weight:900;letter-spacing:-0.02em;color:#FFF">Follow @adamalfarisihehe</span></div>'
     + '<span style="font-size:30px;font-weight:600;color:#A9AEBB">Simpan post ini &amp; kirim ke temen bisnismu.</span>',
     'Sumber: Andon Labs via Dealroom, Let\'s Data Science, FourWeekMBA', nxt=False),
]
for i, html in enumerate(slides, 1):
    open(f'{OUT}/{i:02d}.html', 'w').write(html)
subprocess.run([sys.executable, f'{ROOT}/tools/render_html.py', OUT], check=True)
for f in glob.glob(f'{OUT}/*.html') + glob.glob(f'{OUT}/_foto.png'):
    os.remove(f)
