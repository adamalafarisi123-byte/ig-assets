"""Build carousel 2026-12-09-nano-banana-3 (style v3). Pakai: python3 tools/build_nano_banana_3.py [photo.jpg]"""
import os, sys
D = '2026-12-09-nano-banana-3'
os.makedirs(D, exist_ok=True)
T = 8
PHOTO = sys.argv[1] if len(sys.argv) > 1 else None

HL = ('background: #2F6BFF; color: #FFFFFF; font-weight: 900; text-transform: uppercase; letter-spacing: -0.04em; '
      'padding: 2px 18px 6px; border-radius: 10px; box-shadow: inset 0 3px 0 rgba(255,255,255,0.22), inset 0 -4px 0 rgba(0,0,0,0.18); '
      'text-shadow: 0 3px 8px rgba(0,0,0,0.35); -webkit-box-decoration-break: clone; box-decoration-break: clone')
def hl(t): return f'<span style="{HL}">{t}</span>'
FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=Lora:ital,wght@1,500&display=swap" rel="stylesheet">')
def page(body):
    return f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>body{{margin:0}}</style></head><body>{body}</body></html>'
def std(n, inner, foot_left='', gap=48):
    return page(f'''<div style="width:1080px;height:1350px;box-sizing:border-box;padding:88px 96px;background:#0A0B10;color:#F4F5F8;font-family:Inter,sans-serif;display:flex;flex-direction:column;overflow:hidden">
<div style="display:flex;justify-content:space-between;align-items:center;font-size:26px;font-weight:500;color:#8A90A0"><span>{n:02d} / {T:02d}</span><span>@adamalfarisihehe</span></div>
<div style="flex-grow:1;display:flex;flex-direction:column;justify-content:center;gap:{gap}px">{inner}</div>
<div style="display:flex;justify-content:space-between;align-items:center;font-size:24px;font-weight:500"><span style="color:#8A90A0">{foot_left}</span><span style="font-size:28px;font-weight:600">Geser <span style="color:#2F6BFF">→</span></span></div>
</div>''')
H2 = 'margin:0;font-size:{s}px;line-height:1.15;font-weight:900;letter-spacing:-0.035em'
def h2(t, s=88): return f'<h2 style="{H2.format(s=s)}">{t}</h2>'
def p(t, s=36, c='#D5D8E0'): return f'<p style="margin:0;font-size:{s}px;line-height:1.45;color:{c}">{t}</p>'
def card(label, val, sub='', main=False, vs=72):
    b = '2px solid #2F6BFF' if main else '1px solid #23262F'
    col = '#2F6BFF' if main else '#F4F5F8'
    s = f'<span style="font-size:28px;color:#A9AEBB">{sub}</span>' if sub else ''
    return f'''<div style="background:#12141B;border:{b};border-radius:24px;padding:36px 36px;display:flex;flex-direction:column;gap:12px">
<span style="font-size:24px;font-weight:600;color:#8A90A0;letter-spacing:0.06em">{label}</span>
<span style="font-size:{vs}px;line-height:1;font-weight:900;letter-spacing:-0.03em;color:{col}">{val}</span>{s}</div>'''
def quote(t, who, s=50):
    return f'''<div style="display:flex;flex-direction:column;gap:12px"><p style="margin:0;font-family:Lora,serif;font-style:italic;font-weight:500;font-size:{s}px;line-height:1.2">{t}</p><span style="font-size:26px;color:#8A90A0">{who}</span></div>'''

slides = {}
# 01 cover
if PHOTO:
    photo = f'<img src="{os.path.abspath(PHOTO)}" style="width:1080px;height:520px;object-fit:cover;object-position:center 45%;display:block">'
else:
    photo = ('<div style="width:1080px;height:520px;background:#1C1F28;display:flex;align-items:center;justify-content:center;'
             'font-size:44px;font-weight:800;letter-spacing:0.12em;color:#4A5060">FOTO MENYUSUL</div>')
slides[1] = page(f'''<div style="width:1080px;height:1350px;box-sizing:border-box;background:#0A0B10;color:#F4F5F8;font-family:Inter,sans-serif;display:flex;flex-direction:column;overflow:hidden;position:relative">
<div style="position:relative;width:1080px;height:640px;flex-shrink:0">{photo}
<div style="position:absolute;left:0;right:0;top:240px;height:281px;background:linear-gradient(to bottom,rgba(10,11,16,0),#0A0B10)"></div>
<div style="position:absolute;top:64px;left:80px;right:80px;display:flex;justify-content:space-between;align-items:center;font-size:30px;font-weight:600;color:#FFFFFF">
<span style="background:rgba(10,11,16,0.6);padding:8px 16px;border-radius:8px">01 / {T:02d}</span><span style="background:rgba(10,11,16,0.6);padding:8px 16px;border-radius:8px">@adamalfarisihehe</span></div></div>
<div style="flex-grow:1;margin-top:-90px;position:relative;padding:0 80px 64px;display:flex;flex-direction:column;gap:26px">
<div style="align-self:flex-start;font-size:30px;font-weight:700;letter-spacing:0.12em;color:#FFFFFF;background:#0A0B10;border:2px solid #2F6BFF;border-radius:999px;padding:10px 24px">UPDATE AI · GOOGLE</div>
<h1 style="margin:0;font-size:94px;line-height:1.22;font-weight:900;letter-spacing:-0.035em">Edit 1 objek di foto, sisanya {hl('nggak kesentuh')}</h1>
<p style="margin:0;font-size:40px;line-height:1.35;color:#D5D8E0;max-width:920px">Google rilis Nano Banana 3. Bisa dicoba gratis di Gemini &amp; Google Search.</p>
<div style="flex-grow:1"></div>
<div style="display:flex;justify-content:space-between;align-items:center;font-size:34px;font-weight:600"><span style="color:#8A90A0">Rilis 8 Desember 2026</span><span>Geser <span style="color:#2F6BFF">→</span></span></div>
</div></div>''')

def step(n, t, sub):
    return f'''<div style="display:flex;gap:28px;align-items:flex-start;background:#12141B;border:1px solid #23262F;border-radius:20px;padding:30px 34px">
<span style="font-size:44px;font-weight:900;color:#2F6BFF;line-height:1.1">{n}</span>
<div style="display:flex;flex-direction:column;gap:8px"><span style="font-size:36px;font-weight:800;line-height:1.25">{t}</span><span style="font-size:28px;line-height:1.4;color:#A9AEBB">{sub}</span></div></div>'''

slides[2] = std(2, h2(f'Kenalan dulu: {hl("Nano Banana.")}') +
    '<div style="display:flex;flex-direction:column;gap:20px">' +
    step('AGU 2025', 'Nano Banana pertama rilis', 'Model bikin &amp; edit gambar dari Google, ada di app Gemini.') +
    step('50 M', 'Gambar sudah dibikin', 'Sejak rilis pertama, angka dari Google.') +
    step('8 DES', 'Nano Banana 3 mulai rollout global', 'Generasi ketiga, fokus ke edit yang presisi.') + '</div>' +
    p('Banyak orang pakai, tapi keluhannya sama: minta edit dikit, satu gambar ikut berubah.', 34), foot_left='M = miliar')

slides[3] = std(3, h2(f'Sekarang tinggal tap, coret, atau {hl("sebut objeknya.")}', 84) +
    p('AI ngenalin batas piksel objek itu, lalu cuma bagian itu yang diedit. Background, wajah, dan cahaya lainnya tetap aman.') +
    f'''<div style="background:#12141B;border:2px solid #2F6BFF;border-radius:24px;padding:36px 38px;display:flex;flex-direction:column;gap:14px">
<span style="font-size:26px;font-weight:800;color:#2F6BFF;letter-spacing:0.06em">CONTOH</span>
<span style="font-size:32px;line-height:1.45;color:#D5D8E0">Ganti warna baju pakai kode hex (misal #2F6BFF), atau ganti font tulisan cukup sebut nama fontnya.</span></div>''' +
    quote('“Our best and most precise image model yet.”', 'Google, blog resmi, 8 Desember 2026', 48), gap=44)

slides[4] = std(4, h2(f'Gambar flat bisa {hl("dipecah jadi layer.")}', 88) +
    '<div style="display:flex;flex-direction:column;gap:20px">' +
    step('01', 'Background', 'Dipisah sendiri, bisa diganti total.') +
    step('02', 'Objek', 'Produk, orang, benda: bisa digeser atau diedit satu-satu.') +
    step('03', 'Teks', 'Tulisan di gambar bisa diganti tanpa ngerusak desain.') + '</div>' +
    p('Bagian yang tadinya ketutup objek diisi otomatis sama AI.', 34), gap=44)

slides[5] = std(5, h2(f'Hasilnya siap {hl("cetak &amp; jualan.")}', 88) +
    f'''<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px">{card("BACKGROUND", "Transparan", "buat stiker, ikon, logo", vs=60)}{card("RESOLUSI", "s/d 8K", "1K/2K native, upscale 4K &amp; 8K", main=True, vs=60)}</div>''' +
    card('SEKALI GENERATE DI GEMINI', '4 gambar', 'gratis · pelanggan AI Pro/Ultra bisa sampai 10', vs=88) +
    p('Teks di dalam gambar juga dibikin lebih tajam, bahkan bisa diterjemahin langsung di desainnya.', 34), gap=40)

def col(title, items, main=False):
    b = '2px solid #2F6BFF' if main else '1px solid #23262F'
    li = ''.join(f'<span style="font-size:30px;line-height:1.35;color:#D5D8E0">• {i}</span>' for i in items)
    return f'''<div style="background:#12141B;border:{b};border-radius:24px;padding:34px 32px;display:flex;flex-direction:column;gap:14px">
<span style="font-size:26px;font-weight:800;color:{'#2F6BFF' if main else '#8A90A0'};letter-spacing:0.06em">{title}</span>{li}</div>'''
slides[6] = std(6, h2(f'Mana yang {hl("gratis?")}', 92) +
    f'''<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px">{col("GRATIS (18+)", ["App Gemini", "Google Search (AI Mode &amp; Lens)", "Gemini Notebook"], main=True)}{col("AI PRO / ULTRA", ["Docs, Slides, Drive", "Google Flow", "Sampai 10 gambar sekali jalan"])}</div>''' +
    p('Semua gambar otomatis dapat watermark tak kelihatan (SynthID) + label C2PA. Jadi tetap bisa dicek kalau itu buatan AI.', 34),
    foot_left='Fitur bisa beda per negara. Cek di app Gemini-mu.', gap=44)

slides[7] = std(7, h2(f'3 cara pakai buat {hl("cuan.")}', 84) +
    '<div style="display:flex;flex-direction:column;gap:20px">' +
    step('01', 'Foto produk jadi PNG transparan.', 'Foto pakai HP, hapus background, langsung pajang di katalog.') +
    step('02', 'Revisi desain tanpa bikin ulang.', 'Ganti teks promo, warna, atau font poster lama dalam satu prompt.') +
    step('03', 'Tetap jujur soal AI.', 'Ada watermark-nya. Kasih label konten AI biar akunmu aman.') + '</div>',
    foot_left='Cek ulang detail produk sebelum dipakai jualan.', gap=44)

slides[8] = page(f'''<div style="width:1080px;height:1350px;box-sizing:border-box;padding:88px 96px;background:#0A0B10;color:#F4F5F8;font-family:Inter,sans-serif;display:flex;flex-direction:column;overflow:hidden">
<div style="display:flex;justify-content:space-between;align-items:center;font-size:26px;font-weight:500;color:#8A90A0"><span>08 / {T:02d}</span><span>@adamalfarisihehe</span></div>
<div style="flex-grow:1;display:flex;flex-direction:column;justify-content:center;gap:48px">
{h2(f'Fitur mana yang mau kamu {hl("coba duluan?")}', 92)}
{p('Hapus background, pecah layer, atau upscale 8K? Tulis di kolom komentar.', 38)}
<div style="background:#2F6BFF;border-radius:28px;padding:44px;display:flex;flex-direction:column;gap:12px">
<span style="font-size:30px;font-weight:600;color:#DCE6FF">Mau update AI, tech &amp; finance tiap hari?</span>
<span style="font-size:58px;font-weight:900;letter-spacing:-0.02em;color:#FFFFFF">Follow @adamalfarisihehe</span></div>
<span style="font-size:30px;font-weight:600;color:#A9AEBB">Simpan post ini &amp; kirim ke temen yang jualan online.</span>
</div>
<div style="font-size:22px;color:#8A90A0">Sumber: Google Blog, The Next Web, INITE</div>
</div>''')

for n, h in slides.items():
    open(f'{D}/{n:02d}.html', 'w').write(h)
print('built', len(slides))
