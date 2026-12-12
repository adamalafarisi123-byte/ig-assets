"""Carousel 2026-12-12-meta-edits-plus (style v3).
Pakai: python3 tools/build_meta_edits_plus.py [photos/foto-slide-1.jpg]
"""
import os, sys, glob, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, '2026-12-12-meta-edits-plus')
os.makedirs(OUT, exist_ok=True)
PHOTO = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else None
N = 8

def hl(t):
    return ('<span style="background:#2F6BFF;color:#FFF;font-weight:900;text-transform:uppercase;letter-spacing:-0.04em;'
            'padding:2px 18px 6px;border-radius:10px;box-shadow:inset 0 3px 0 rgba(255,255,255,.22),inset 0 -4px 0 rgba(0,0,0,.18);'
            f'text-shadow:0 3px 8px rgba(0,0,0,.35);-webkit-box-decoration-break:clone;box-decoration-break:clone">{t}</span>')

HEAD = '<!doctype html><html lang="id"><head><meta charset="utf-8"><style>body{margin:0}p,h1,h2{margin:0}</style></head><body>'
BASE = 'width:1080px;height:1350px;box-sizing:border-box;background:#0A0B10;color:#F4F5F8;font-family:Inter,sans-serif;display:flex;flex-direction:column;overflow:hidden'
NEXT = '<span style="font-size:28px;font-weight:600">Geser <span style="color:#2F6BFF">→</span></span>'
CARD = 'background:#12141B;border:1px solid #23262F;border-radius:24px'
MAIN = 'background:#12141B;border:2px solid #2F6BFF;border-radius:28px'

def h2(t, size=88): return f'<h2 style="font-size:{size}px;line-height:1.18;font-weight:900;letter-spacing:-0.035em">{t}</h2>'
def p(t, size=36, color='#D5D8E0'): return f'<p style="font-size:{size}px;line-height:1.45;color:{color}">{t}</p>'

def page(i, body, foot_left='', nxt=True, gap=48):
    return (f'{HEAD}<div style="{BASE};padding:88px 96px">'
            f'<div style="display:flex;justify-content:space-between;font-size:26px;font-weight:500;color:#8A90A0"><span>{i:02d} / {N:02d}</span><span>@adamalfarisihehe</span></div>'
            f'<div style="flex-grow:1;display:flex;flex-direction:column;justify-content:center;gap:{gap}px">{body}</div>'
            f'<div style="display:flex;justify-content:space-between;align-items:center;font-size:24px;font-weight:500;color:#8A90A0;min-height:36px">'
            f'<span>{foot_left}</span><span style="color:#F4F5F8">{NEXT if nxt else ""}</span></div></div></body></html>')

def row(tag, title, sub, w=190, main=False):
    return (f'<div style="display:flex;gap:28px;align-items:center;{MAIN if main else CARD};padding:34px 36px">'
            f'<span style="font-size:48px;font-weight:900;color:#2F6BFF;min-width:{w}px;letter-spacing:-0.02em;white-space:nowrap">{tag}</span>'
            f'<div style="display:flex;flex-direction:column;gap:8px"><span style="font-size:34px;font-weight:800;line-height:1.25">{title}</span>'
            f'<span style="font-size:28px;line-height:1.4;color:#A9AEBB">{sub}</span></div></div>')
def stack(*r): return '<div style="display:flex;flex-direction:column;gap:20px">' + ''.join(r) + '</div>'

# 01 cover
if PHOTO:
    img = f'<img src="file://{PHOTO}" style="width:1080px;height:520px;object-fit:cover;object-position:center 30%;display:block">'
else:
    img = ('<div style="width:1080px;height:520px;background:#1C1F28;display:flex;align-items:center;justify-content:center;'
           'font-size:44px;font-weight:800;letter-spacing:.1em;color:#6B7182">FOTO MENYUSUL</div>')
chip = 'background:rgba(10,11,16,.6);padding:8px 16px;border-radius:8px'
s1 = (f'{HEAD}<div style="{BASE};position:relative"><div style="position:relative;width:1080px;height:640px;flex-shrink:0">{img}'
      '<div style="position:absolute;left:0;right:0;top:240px;height:281px;background:linear-gradient(to bottom,rgba(10,11,16,0),#0A0B10)"></div>'
      f'<div style="position:absolute;top:64px;left:80px;right:80px;display:flex;justify-content:space-between;font-size:30px;font-weight:600;color:#FFF"><span style="{chip}">01 / {N:02d}</span><span style="{chip}">@adamalfarisihehe</span></div></div>'
      '<div style="flex-grow:1;margin-top:-90px;position:relative;padding:0 80px 64px;display:flex;flex-direction:column;gap:26px">'
      '<div style="align-self:flex-start;font-size:30px;font-weight:700;letter-spacing:.12em;background:#0A0B10;border:2px solid #2F6BFF;border-radius:999px;padding:10px 24px">UPDATE KREATOR · META EDITS</div>'
      f'<h1 style="font-size:94px;line-height:1.22;font-weight:900;letter-spacing:-0.035em">Rival CapCut dari Meta kini ada {hl("paket berbayar")}</h1>'
      '<p style="font-size:40px;line-height:1.35;color:#D5D8E0;max-width:920px">Edits sekarang punya cloud: ada jatah gratis, ada yang $4,99 per bulan.</p>'
      '<div style="flex-grow:1"></div><div style="display:flex;justify-content:space-between;font-size:34px;font-weight:600"><span style="color:#8A90A0">Cek dulu sebelum langganan</span>'
      '<span>Geser <span style="color:#2F6BFF">→</span></span></div></div></div></body></html>')

slides = [s1,
page(2, h2(f'Apa aja yang {hl("baru?")}') + stack(
        row('10 GB', 'Edits Cloud, gratis', 'Simpan project video online, nggak numpuk di HP.'),
        row('200 GB', 'Edits Plus, $4,99/bulan', 'Ruang cloud 20x lebih lega.', main=True),
        row('AI +', 'Limit AI lebih tinggi', 'Buat pelanggan Edits Plus.')),
     'Diumumkan 10 Desember 2026'),
page(3, h2(f'Bayar $4,99, dapat {hl("20x lipat")}')
     + f'<div style="{CARD};padding:40px 44px;display:flex;flex-direction:column;gap:10px"><span style="font-size:26px;font-weight:600;color:#8A90A0;letter-spacing:.06em">GRATIS</span><span style="font-size:92px;line-height:1.05;font-weight:900">10 GB</span></div>'
     + f'<div style="{MAIN};padding:48px 44px;display:flex;flex-direction:column;gap:10px"><span style="font-size:26px;font-weight:600;color:#8A90A0;letter-spacing:.06em">EDITS PLUS · $4,99 / BULAN</span><span style="font-size:150px;line-height:1.05;font-weight:900;letter-spacing:-0.04em;color:#2F6BFF">200 GB</span></div>'
     + p('Harga rupiah belum diumumkan, dan paketnya bisa beda tiap negara atau akun.', 34, '#A9AEBB'), gap=32),
page(4, h2(f'Fitur AI yang {hl("jatahnya naik")}') + stack(
        row('01', 'Transisi otomatis', 'Transisi antar klip dibikinin AI.', w=80),
        row('02', 'Restyle video', 'Ubah gaya tampilan videomu pakai AI.', w=80),
        row('03', 'Edits assistant', 'Baca data performa Instagram + bantu cari ide konten.', w=80))
     + p('Tapi Meta belum kasih angka: berapa kali tambahan jatahnya.', 34, '#A9AEBB')),
page(5, '<span style="font-size:28px;font-weight:700;letter-spacing:.12em;color:#2F6BFF">TUNGGU DULU</span>'
     + h2(f'Ekstra AI-nya {hl("baru di Amerika")}', 92)
     + p('Jatah AI tambahan dan Edits assistant saat ini cuma tersedia di Amerika Serikat.', 38)
     + f'<div style="{MAIN};padding:44px 44px;display:flex;flex-direction:column;gap:14px"><span style="font-size:26px;font-weight:600;color:#8A90A0;letter-spacing:.06em">BUAT KREATOR INDONESIA</span><span style="font-size:52px;line-height:1.25;font-weight:900">Belum ada info jadwal maupun harga lokal.</span></div>'),
page(6, h2(f'Cara backup {hl("project-mu")}') + stack(
        row('1', 'Buka tab Projects', 'Di aplikasi Edits.', w=56),
        row('2', 'Tap ikon cloud di atas', 'Muncul kalau fiturnya sudah sampai di akunmu.', w=56),
        row('3', 'Tahan project, pilih Sync to Cloud', 'Kamu yang pilih. Nggak semua otomatis ke-upload.', w=56))
     + p('Catatan: project iPhone nggak bisa dilanjut di Android, begitu juga sebaliknya.', 34), 'Rilis bertahap, tergantung akun &amp; wilayah'),
page(7, h2(f'3 pelajaran buat {hl("kreator")}', 80) + stack(
        row('01', 'Habisin yang gratis dulu.', 'Upgrade kalau 10 GB beneran udah mentok.', w=80),
        row('02', 'Jangan bayar demi fitur yang belum ada.', 'Cek dulu apa yang aktif di akunmu.', w=80),
        row('03', 'Cloud bukan satu-satunya backup.', 'Simpan juga video final dan file mentah penting.', w=80))),
page(8, h2(f'Kamu tim CapCut atau {hl("Edits?")}', 100)
     + p('Komen "CAPCUT" atau "EDITS", plus alasanmu.', 38)
     + '<div style="background:#2F6BFF;border-radius:28px;padding:44px;display:flex;flex-direction:column;gap:12px"><span style="font-size:30px;font-weight:600;color:#DCE6FF">Mau update AI, tech &amp; finance tiap hari?</span><span style="font-size:58px;font-weight:900;letter-spacing:-0.02em;color:#FFF">Follow @adamalfarisihehe</span></div>'
     + '<span style="font-size:30px;font-weight:600;color:#A9AEBB">Simpan post ini &amp; kirim ke temen ngontenmu.</span>',
     'Sumber: TechRepublic, Business Standard, Android Headlines (11 Des 2026)', nxt=False),
]
for i, html in enumerate(slides, 1):
    open(f'{OUT}/{i:02d}.html', 'w').write(html)
subprocess.run([sys.executable, f'{ROOT}/tools/render_html.py', OUT], check=True)
for f in glob.glob(f'{OUT}/*.html'):
    os.remove(f)
