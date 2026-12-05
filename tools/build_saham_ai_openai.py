"""Build carousel 2026-12-05-saham-ai-openai (style v3).
Pakai: python3 tools/build_saham_ai_openai.py [photos/foto.jpg]  lalu python3 tools/render_html.py <folder>
"""
import sys, os, shutil, re
D = '2026-12-05-saham-ai-openai'
os.makedirs(D, exist_ok=True)
T = 8
HL = lambda s: f'<span style="background:#2F6BFF;color:#fff;font-weight:900;text-transform:uppercase;letter-spacing:-0.04em;padding:2px 18px 6px;border-radius:10px;box-shadow:inset 0 3px 0 rgba(255,255,255,.22),inset 0 -4px 0 rgba(0,0,0,.18);text-shadow:0 3px 8px rgba(0,0,0,.35);-webkit-box-decoration-break:clone;box-decoration-break:clone">{s}</span>'
GESER = '<span style="font-size:28px;font-weight:600;color:#F4F5F8">Geser <span style="color:#2F6BFF">→</span></span>'
HEAD = '<!doctype html><html lang="id"><head><meta charset="utf-8"><style>body{margin:0}</style></head><body>'
BASE = 'width:1080px;height:1350px;box-sizing:border-box;background:#0A0B10;color:#F4F5F8;font-family:Inter,sans-serif;display:flex;flex-direction:column;overflow:hidden'
def H(t, s=80): return f'<h2 style="margin:0;font-size:{s}px;line-height:1.18;font-weight:900;letter-spacing:-0.035em">{t}</h2>'
def P(t, s=36, c='#D5D8E0'): return f'<p style="margin:0;font-size:{s}px;line-height:1.45;color:{c}">{t}</p>'
def card(inner, main=False, pad='40px 40px'):
    b = '2px solid #2F6BFF' if main else '1px solid #23262F'
    return f'<div style="background:#12141B;border:{b};border-radius:24px;padding:{pad};display:flex;flex-direction:column;gap:12px">{inner}</div>'
def lab(t, c='#8A90A0'): return f'<span style="font-size:26px;font-weight:700;color:{c};letter-spacing:.06em">{t}</span>'
def big(t, s=120, c='#2F6BFF'): return f'<span style="font-size:{s}px;line-height:1.05;font-weight:900;letter-spacing:-0.04em;color:{c}">{t}</span>'
def slide(n, body, src='', geser=True):
    return (HEAD + f'<div style="{BASE};padding:88px 96px"><div style="display:flex;justify-content:space-between;font-size:26px;font-weight:500;color:#8A90A0"><span>{n:02d} / {T:02d}</span><span>@adamalfarisihehe</span></div>'
        f'<div style="flex-grow:1;display:flex;flex-direction:column;justify-content:center;gap:44px">{body}</div>'
        f'<div style="display:flex;justify-content:space-between;align-items:center;gap:24px;font-size:22px;color:#8A90A0"><span>{src}</span>{GESER if geser else ""}</div></div></body></html>')

# 1. cover
if len(sys.argv) > 1:
    shutil.copy(sys.argv[1], f'{D}/photo.jpg')
    foto = '<img src="photo.jpg" style="width:1080px;height:520px;object-fit:cover;object-position:center 20%;display:block">'
else:
    foto = '<div style="width:1080px;height:520px;background:#2A2D36;display:flex;align-items:center;justify-content:center;font-size:44px;font-weight:800;letter-spacing:.12em;color:#8A90A0">FOTO MENYUSUL</div>'
tag = 'style="background:rgba(10,11,16,.6);padding:8px 16px;border-radius:8px"'
cover = (HEAD + f'<div style="{BASE}"><div style="position:relative;width:1080px;height:640px;flex-shrink:0">{foto}'
  '<div style="position:absolute;left:0;right:0;top:240px;height:281px;background:linear-gradient(to bottom,rgba(10,11,16,0),#0A0B10)"></div>'
  f'<div style="position:absolute;top:64px;left:80px;right:80px;display:flex;justify-content:space-between;font-size:30px;font-weight:600;color:#fff"><span {tag}>01 / {T:02d}</span><span {tag}>@adamalfarisihehe</span></div></div>'
  '<div style="flex-grow:1;margin-top:-90px;position:relative;padding:0 80px 64px;display:flex;flex-direction:column;gap:26px">'
  '<div style="align-self:flex-start;font-size:30px;font-weight:700;letter-spacing:.12em;background:#0A0B10;border:2px solid #2F6BFF;border-radius:999px;padding:10px 24px">SAHAM AI · $NVDA</div>'
  f'<h1 style="margin:0;font-size:94px;line-height:1.22;font-weight:900;letter-spacing:-0.035em">Satu laporan, saham AI {HL("langsung rontok")}</h1>'
  '<p style="margin:0;font-size:40px;line-height:1.35;color:#D5D8E0;max-width:920px">Nvidia ditutup turun 7,8% setelah muncul kabar soal pendapatan OpenAI.</p>'
  '<div style="flex-grow:1"></div><div style="display:flex;justify-content:space-between;font-size:34px;font-weight:600"><span style="color:#8A90A0">Jumat merah, 4 Des 2026</span><span>Geser <span style="color:#2F6BFF">→</span></span></div></div></div></body></html>')

s = [cover]
s.append(slide(2, H(f'Isi laporannya: OpenAI {HL("meleset target")}')
  + card(lab('PENDAPATAN DISETAHUNKAN, AKHIR NOV') + big('~US$50 M', 130) + '<span style="font-size:32px;color:#A9AEBB">M = miliar</span>', True)
  + card(lab('DIBANDING TARGET INTERNAL KUARTAL 4') + big('Hampir 20% di bawah', 60, '#F4F5F8'))
  + P('Ini laporan Wall Street Journal dari sumber orang dalam, bukan laporan keuangan resmi.', 32, '#A9AEBB'), 'Sumber: WSJ, via The Next Web'))
s.append(slide(3, H(f'Yang bikin kaget: angkanya {HL("jalan di tempat")}')
  + P('Menurut WSJ, angka US$50 miliar itu kurang lebih sama dengan dua bulan sebelumnya.', 40)
  + card(lab('ISTILAHNYA', '#2F6BFF') + '<span style="font-size:44px;font-weight:800">“Pendapatan disetahunkan”</span>' + P('Pemasukan periode pendek yang diproyeksikan jadi setahun penuh. Jadi bukan uang yang sudah masuk selama 12 bulan.', 32, '#A9AEBB'))
  + P('Buat bisnis yang dihargai karena tumbuh kencang, mandek itu alarm.', 36), 'Sumber: WSJ, via The Next Web'))
def row(a, b, main=False):
    return (f'<div style="display:flex;justify-content:space-between;align-items:center;background:#12141B;border:{"2px solid #2F6BFF" if main else "1px solid #23262F"};border-radius:20px;padding:30px 38px">'
            f'<span style="font-size:36px;font-weight:700">{a}</span>' + big(b, 60, '#2F6BFF' if main else '#F4F5F8') + '</div>')
s.append(slide(4, H(f'Pasar langsung {HL("kebakaran")}')
  + '<div style="display:flex;flex-direction:column;gap:18px">' + row('Nvidia ($NVDA)', '−7,8%', True) + row('SoftBank (Jepang)', '−7%') + row('Kospi (Korea)', '−5%') + row('Nasdaq', '−2,4%') + '</div>'
  + P('Catatan: hari itu juga ada sentimen lain, termasuk Nvidia yang menunda laporan keuangannya. Jadi bukan cuma satu penyebab.', 30, '#A9AEBB'), 'Penutupan 4 Des 2026. Sumber: Yahoo Finance, The Next Web'))
s.append(slide(5, H(f'Kenapa satu startup bisa {HL("goyang pasar?")}')
  + card(lab('KOMITMEN KOMPUTASI OPENAI SAMPAI 2030') + big('~US$750 M', 120) + '<span style="font-size:32px;color:#A9AEBB">sekitar US$750 miliar, menurut laporan WSJ</span>', True)
  + P('Komitmen segede itu artinya banyak vendor chip dan cloud berharap dibayar OpenAI.', 38)
  + P('Kalau pemasukan OpenAI melambat, investor mulai nanya: duit buat bayarnya dari mana?', 38), 'Sumber: WSJ, via Trending Topics &amp; HuggingNews'))
s.append(slide(6, H(f'Jawaban OpenAI: ini {HL("masih awal")}')
  + '<div style="display:flex;flex-direction:column;gap:18px"><p style="margin:0;font-family:Lora,serif;font-style:italic;font-size:52px;line-height:1.28">“We are still in the very early stages of realizing the economic potential of this technology.”</p><span style="font-size:26px;color:#8A90A0">Juru bicara OpenAI</span></div>'
  + P('Artinya: potensi ekonomi teknologi ini menurut mereka masih di tahap sangat awal.', 34, '#A9AEBB')
  + card(lab('YANG PERLU DIINGAT', '#2F6BFF') + P('Kuartal 4 baru selesai akhir Desember. Dan pendapatan kuartal 3 OpenAI dilaporkan tembus US$10 miliar untuk pertama kalinya.', 34)), 'Sumber: HuggingNews, The Next Web, Trending Topics'))
def les(n, a, b):
    return f'<div style="display:flex;gap:28px;background:#12141B;border:1px solid #23262F;border-radius:20px;padding:32px 34px"><span style="font-size:44px;font-weight:900;color:#2F6BFF;line-height:1.1">{n}</span><div style="display:flex;flex-direction:column;gap:8px"><span style="font-size:34px;font-weight:800;line-height:1.25">{a}</span><span style="font-size:28px;line-height:1.4;color:#A9AEBB">{b}</span></div></div>'
s.append(slide(7, H(f'3 pelajaran buat {HL("investor ritel")}')
  + '<div style="display:flex;flex-direction:column;gap:20px">'
  + les('01', 'Harga saham itu soal ekspektasi.', 'Pemasukan gede pun bisa mengecewakan kalau harapannya lebih gede.')
  + les('02', 'Cek siapa bergantung ke siapa.', 'Beli beberapa saham AI belum tentu diversifikasi. Bisa jadi sumber duitnya sama.')
  + les('03', 'Jangan panik dari satu headline.', 'Baca sumbernya, cek mana fakta resmi dan mana “kata orang dalam”.')
  + '</div>', 'Bukan ajakan beli/jual saham. DYOR.'))
s.append(slide(8, H(f'Menurut kamu ini {HL("AI bubble")} atau cuma koreksi?', 92)
  + P('Komen <b>BUBBLE</b> atau <b>KOREKSI</b>, plus alasan kamu.', 40)
  + '<div style="background:#2F6BFF;border-radius:28px;padding:44px;display:flex;flex-direction:column;gap:12px"><span style="font-size:30px;font-weight:600;color:#DCE6FF">Mau update AI, tech &amp; finance tiap hari?</span><span style="font-size:58px;font-weight:900;color:#fff">Follow @adamalfarisihehe</span></div>'
  + '<span style="font-size:30px;font-weight:600;color:#A9AEBB">Simpan post ini &amp; kirim ke temen yang pegang saham AI.</span>',
  'Sumber: WSJ, The Next Web, Yahoo Finance, Trending Topics, HuggingNews', False))
for i, h in enumerate(s, 1):
    open(f'{D}/{i:02d}.html', 'w').write(h)
