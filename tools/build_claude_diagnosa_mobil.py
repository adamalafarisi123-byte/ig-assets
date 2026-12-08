"""Build carousel 2026-12-08-claude-diagnosa-mobil (style v3). Pakai: python3 tools/build_claude_diagnosa_mobil.py [photo.jpg]"""
import os, sys
D = '2026-12-08-claude-diagnosa-mobil'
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
<div style="align-self:flex-start;font-size:30px;font-weight:700;letter-spacing:0.12em;color:#FFFFFF;background:#0A0B10;border:2px solid #2F6BFF;border-radius:999px;padding:10px 24px">CERITA VIRAL · AI</div>
<h1 style="margin:0;font-size:94px;line-height:1.22;font-weight:900;letter-spacing:-0.035em">Rekam suara mobil 2 menit, AI {hl('tahu rusaknya')}</h1>
<p style="margin:0;font-size:40px;line-height:1.35;color:#D5D8E0;max-width:920px">Pas dicek montir, diagnosisnya sama persis.</p>
<div style="flex-grow:1"></div>
<div style="display:flex;justify-content:space-between;align-items:center;font-size:34px;font-weight:600"><span style="color:#8A90A0">Viral di Reddit minggu ini</span><span>Geser <span style="color:#2F6BFF">→</span></span></div>
</div></div>''')

slides[2] = std(2, h2(f'Lagi nyetir pulang, tiba-tiba ada {hl("suara aneh.")}') +
    quote('“Dengung pelan, kayak ada orang nge-tune motor di sebelah saya.”', 'Pemilik mobil, akun Reddit u/poetry_in_shm (r/ClaudeAI)') +
    p('Bukan bunyi keras. Cuma dengung rendah yang muncul pas mobil jalan. Tipe masalah yang susah dijelasin ke bengkel.'))

slides[3] = std(3, h2(f'Dia cuma {hl("rekam pakai HP.")}') +
    f'''<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px">{card("REKAMAN", "2 menit")}{card("KECEPATAN", "±32 km/j", "sekitar 20 mph")}</div>''' +
    card('WAKTU AI MIKIR', '18 menit', 'model Claude Opus 5.5 (setelan Max)', main=True, vs=110) +
    p('Rekamannya diambil sambil keliling jalan dekat rumah, lalu dikasih ke AI bareng info kecepatannya.', 34), foot_left='Kecepatan dikonversi dari 20 mph')

def step(n, t, sub):
    return f'''<div style="display:flex;gap:28px;align-items:flex-start;background:#12141B;border:1px solid #23262F;border-radius:20px;padding:30px 34px">
<span style="font-size:44px;font-weight:900;color:#2F6BFF;line-height:1.1">{n}</span>
<div style="display:flex;flex-direction:column;gap:8px"><span style="font-size:36px;font-weight:800;line-height:1.25">{t}</span><span style="font-size:28px;line-height:1.4;color:#A9AEBB">{sub}</span></div></div>'''
slides[4] = std(4, h2(f'Yang AI lakuin: {hl("bedah suaranya.")}', 84) +
    f'<div style="display:flex;flex-direction:column;gap:20px">' +
    step('→', 'Bikin spektrogram', 'Semacam “peta” frekuensi suara dari detik ke detik.') +
    step('→', 'Cocokin sama kecepatan mobil', 'Cari dengung yang ikut berubah sesuai laju roda.') +
    step('→', 'Kasih tebakan', 'Bantalan roda belakang (wheel bearing) mulai rusak.') + '</div>', gap=44)

slides[5] = std(5, h2(f'Lalu dibawa ke montir. {hl("Hasilnya sama.")}', 88) +
    f'''<div style="background:#12141B;border:2px solid #2F6BFF;border-radius:28px;padding:44px 44px;display:flex;flex-direction:column;gap:14px">
<span style="font-size:26px;font-weight:600;color:#8A90A0;letter-spacing:0.06em">DIAGNOSIS MONTIR</span>
<span style="font-size:68px;line-height:1.1;font-weight:900;letter-spacing:-0.03em;color:#2F6BFF">Bantalan roda belakang</span>
<span style="font-size:30px;color:#A9AEBB">Persis yang ditebak AI dari rekaman 2 menit tadi.</span></div>''' +
    p('Wheel bearing yang rusak memang khas bunyinya: dengung yang makin kerasa saat mobil makin kencang.'))

slides[6] = std(6, h2(f'Tapi tunggu. {hl("Jangan langsung percaya.")}', 84) +
    quote('“One correct result is not a reliable system.”', 'Gadget Review, 3 Desember 2026', 48) +
    p('Ini satu cerita dari pemiliknya sendiri, belum ada laporan bengkel yang dicek pihak lain. Rekaman HP juga gampang kecampur suara jalan, ban, dan kabin.', 34) +
    p('Satu kali bener belum tentu selalu bener.', 38, '#F4F5F8'))

slides[7] = std(7, h2(f'3 pelajaran buat {hl("kamu.")}', 80) +
    '<div style="display:flex;flex-direction:column;gap:20px">' +
    step('01', 'Kasih AI data + konteks, bukan cuma nanya.', 'Rekaman, foto, angka, gejala. Makin lengkap, makin tajam jawabannya.') +
    step('02', 'Pakai AI buat paham masalah dulu.', 'Ke bengkel jadi bisa nanya lebih pinter dan nggak gampang dibodohi.') +
    step('03', 'Keputusan akhir tetap di ahlinya.', 'Jangan bongkar sendiri cuma modal jawaban AI.') + '</div>',
    foot_left='Mobil bermasalah? Tetap cek ke bengkel resmi/terpercaya.', gap=44)

slides[8] = page(f'''<div style="width:1080px;height:1350px;box-sizing:border-box;padding:88px 96px;background:#0A0B10;color:#F4F5F8;font-family:Inter,sans-serif;display:flex;flex-direction:column;overflow:hidden">
<div style="display:flex;justify-content:space-between;align-items:center;font-size:26px;font-weight:500;color:#8A90A0"><span>08 / {T:02d}</span><span>@adamalfarisihehe</span></div>
<div style="flex-grow:1;display:flex;flex-direction:column;justify-content:center;gap:48px">
{h2(f'Kamu udah pakai AI buat {hl("masalah sehari-hari?")}', 92)}
{p('Benerin HP, cek tagihan, bikin itinerary, apa pun. Cerita di kolom komentar, siapa tau idenya kepake orang lain.', 38)}
<div style="background:#2F6BFF;border-radius:28px;padding:44px;display:flex;flex-direction:column;gap:12px">
<span style="font-size:30px;font-weight:600;color:#DCE6FF">Mau update AI, tech &amp; finance tiap hari?</span>
<span style="font-size:58px;font-weight:900;letter-spacing:-0.02em;color:#FFFFFF">Follow @adamalfarisihehe</span></div>
<span style="font-size:30px;font-weight:600;color:#A9AEBB">Simpan post ini &amp; kirim ke temen yang mobilnya lagi bunyi aneh.</span>
</div>
<div style="font-size:22px;color:#8A90A0">Sumber: Reddit r/ClaudeAI, XDA Developers, Gadget Review, Tom's Hardware</div>
</div>''')

for n, h in slides.items():
    open(f'{D}/{n:02d}.html', 'w').write(h)
print('built', len(slides))
