"""Build carousel 2026-12-10-alibaba-happywan (style v3). Pakai: python3 tools/build_alibaba_happywan.py [photo.jpg]"""
import os, sys
D = '2026-12-10-alibaba-happywan'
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
<div style="align-self:flex-start;font-size:30px;font-weight:700;letter-spacing:0.12em;color:#FFFFFF;background:#0A0B10;border:2px solid #2F6BFF;border-radius:999px;padding:10px 24px">VIDEO AI · ALIBABA</div>
<h1 style="margin:0;font-size:94px;line-height:1.22;font-weight:900;letter-spacing:-0.035em">Video AI 45 detik, {hl('sekali generate')}</h1>
<p style="margin:0;font-size:40px;line-height:1.35;color:#D5D8E0;max-width:920px">Alibaba rilis HappyWan. Udah lengkap sama suara &amp; dialog.</p>
<div style="flex-grow:1"></div>
<div style="display:flex;justify-content:space-between;align-items:center;font-size:34px;font-weight:600"><span style="color:#8A90A0">Rilis 7 Desember 2026</span><span>Geser <span style="color:#2F6BFF">→</span></span></div>
</div></div>''')

def step(n, t, sub, w=None):
    ws = f'min-width:{w}px;' if w else ''
    return f'''<div style="display:flex;gap:28px;align-items:flex-start;background:#12141B;border:1px solid #23262F;border-radius:20px;padding:30px 34px">
<span style="font-size:44px;font-weight:900;color:#2F6BFF;line-height:1.1;{ws}">{n}</span>
<div style="display:flex;flex-direction:column;gap:8px"><span style="font-size:36px;font-weight:800;line-height:1.25">{t}</span><span style="font-size:28px;line-height:1.4;color:#A9AEBB">{sub}</span></div></div>'''

slides[2] = std(2, h2(f'Selama ini video AI itu {hl("pendek banget.")}', 88) +
    p('Mayoritas generator cuma bikin klip 5–10 detik. Mau bikin video 1 menit? Harus generate berkali-kali, lalu disambung manual.') +
    f'''<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px">{card("GOOGLE FLOW", "15 dtk", "per generate", vs=72)}{card("KLING 4.0 · SEEDANCE 2.5", "30 dtk", "per generate", vs=72)}</div>''' +
    p('Masalah klasiknya: wajah karakter suka berubah tiap ganti klip.', 34, '#A9AEBB'), gap=44)

slides[3] = std(3, h2(f'HappyWan langsung {hl("45 detik.")}', 92) +
    f'''<div style="background:#12141B;border:2px solid #2F6BFF;border-radius:28px;padding:48px 44px;display:flex;flex-direction:column;gap:12px">
<span style="font-size:26px;font-weight:600;color:#8A90A0;letter-spacing:0.06em">DURASI MAKS, SEKALI PROSES</span>
<span style="font-size:150px;line-height:1;font-weight:900;letter-spacing:-0.04em;color:#2F6BFF">45 dtk</span>
<span style="font-size:30px;color:#A9AEBB">naik dari 30 detik di versi sebelumnya (Wan3.0)</span></div>''' +
    '<div style="display:flex;flex-direction:column;gap:20px">' +
    step('01', 'Suara ikut jadi', 'Dialog &amp; musik langsung nyatu di video, 30+ bahasa &amp; dialek.') +
    step('02', 'Sampai 1080p', 'Rasio fleksibel: 9:16 buat Reels/TikTok sampai 21:9.') + '</div>', gap=40)

slides[4] = std(4, h2(f'Bisa kasih {hl("70 referensi")} sekaligus.', 88) +
    f'''<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px">{card("GAMBAR", "50", vs=96)}{card("VIDEO", "10", vs=96)}{card("AUDIO", "10", vs=96)}</div>''' +
    p('Tujuannya: karakter, properti, dan lokasi tetap konsisten dari shot ke shot. Wajah talent nggak ganti-ganti di tengah video.') +
    p('Bisa juga edit klip yang udah ada, atau perpanjang video ke depan &amp; ke belakang.', 34, '#A9AEBB'), gap=44)

slides[5] = std(5, '<span style="font-size:26px;font-weight:600;letter-spacing:0.12em;color:#2F6BFF">PLOT TWIST</span>' +
    h2(f'Sebelum diumumkan, dia udah {hl("juara diam-diam.")}', 84) +
    p('Di leaderboard Higgsfield Arena, model misterius bernama “Black Falcon” nangkring di puncak lewat voting buta. Ternyata itu HappyWan.') +
    quote('“No outside test has checked that claim yet.”', 'The Next Web, soal klaim “45 detik pertama di dunia”', 48), gap=44)

slides[6] = std(6, h2(f'Harganya {hl("berapa?")}', 92) +
    f'''<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px">{card("480P", "$0,05", "per detik", vs=60)}{card("720P", "$0,10", "per detik", vs=60)}{card("1080P", "$0,20", "per detik", main=True, vs=60)}</div>''' +
    card('VIDEO 45 DETIK FULL HD', '± $9', 'belum termasuk biaya input video &amp; edit', main=True, vs=110) +
    p('Ada di fal, Runway, Higgsfield, sampai Alibaba Cloud. Di fal lagi diskon 50% sampai 14 Desember.', 34), foot_left='Harga per platform bisa beda.', gap=40)

slides[7] = std(7, h2(f'3 pelajaran buat {hl("kreator.")}', 84) +
    '<div style="display:flex;flex-direction:column;gap:20px">' +
    step('01', 'Skill naskah makin mahal.', 'Video panjang butuh alur &amp; storyboard, bukan cuma prompt 1 kalimat.') +
    step('02', 'Kumpulin aset referensimu.', 'Foto produk, karakter, suara. Itu kunci video yang konsisten.') +
    step('03', 'Tetap cek hasilnya.', 'Belum ada uji independen. Gerakan kamera ekstrem masih kalah sama Seedance.') + '</div>',
    foot_left='Bukan konten berbayar.', gap=44)

slides[8] = page(f'''<div style="width:1080px;height:1350px;box-sizing:border-box;padding:88px 96px;background:#0A0B10;color:#F4F5F8;font-family:Inter,sans-serif;display:flex;flex-direction:column;overflow:hidden">
<div style="display:flex;justify-content:space-between;align-items:center;font-size:26px;font-weight:500;color:#8A90A0"><span>08 / {T:02d}</span><span>@adamalfarisihehe</span></div>
<div style="flex-grow:1;display:flex;flex-direction:column;justify-content:center;gap:48px">
{h2(f'45 detik video AI, mau kamu {hl("bikin apa?")}', 92)}
{p('Iklan produk, film pendek, atau konten edukasi? Tulis idemu di kolom komentar.', 38)}
<div style="background:#2F6BFF;border-radius:28px;padding:44px;display:flex;flex-direction:column;gap:12px">
<span style="font-size:30px;font-weight:600;color:#DCE6FF">Mau update AI, tech &amp; finance tiap hari?</span>
<span style="font-size:58px;font-weight:900;letter-spacing:-0.02em;color:#FFFFFF">Follow @adamalfarisihehe</span></div>
<span style="font-size:30px;font-weight:600;color:#A9AEBB">Simpan post ini &amp; kirim ke temen yang hobi bikin video.</span>
</div>
<div style="font-size:22px;color:#8A90A0">Sumber: The Next Web, AlphaSignal, Cryptopolitan</div>
</div>''')

for n, h in slides.items():
    open(f'{D}/{n:02d}.html', 'w').write(h)
print('built', len(slides))
