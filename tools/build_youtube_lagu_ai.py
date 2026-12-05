"""Build carousel 2026-12-06-youtube-lagu-ai (style v3).
Pakai: python3 tools/build_saham_ai_openai.py [photos/foto.jpg]  lalu python3 tools/render_html.py <folder>
"""
import sys, os, shutil, re
D = '2026-12-06-youtube-lagu-ai'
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
  '<div style="align-self:flex-start;font-size:30px;font-weight:700;letter-spacing:.12em;background:#0A0B10;border:2px solid #2F6BFF;border-radius:999px;padding:10px 24px">YOUTUBE · LAGU AI</div>'
  f'<h1 style="margin:0;font-size:94px;line-height:1.22;font-weight:900;letter-spacing:-0.035em">Jatah duit lagu full AI {HL("resmi dicoret")}</h1>'
  '<p style="margin:0;font-size:40px;line-height:1.35;color:#D5D8E0;max-width:920px">Nggak kebagian lagi duit langganan YouTube Music &amp; Premium.</p>'
  '<div style="flex-grow:1"></div><div style="display:flex;justify-content:space-between;font-size:34px;font-weight:600"><span style="color:#8A90A0">Diumumkan 4 Des 2026</span><span>Geser <span style="color:#2F6BFF">→</span></span></div></div></div></body></html>')

s = [cover]
def item(n,t,d,main=False):
    return (f'<div style="display:flex;gap:28px;background:#12141B;border:{"2px solid #2F6BFF" if main else "1px solid #23262F"};border-radius:20px;padding:32px 34px">'
      f'<span style="font-size:44px;font-weight:900;color:#2F6BFF;line-height:1.1">{n}</span><div style="display:flex;flex-direction:column;gap:8px"><span style="font-size:34px;font-weight:800;line-height:1.3">{t}</span><span style="font-size:28px;line-height:1.45;color:#A9AEBB">{d}</span></div></div>')
def stack(*x): return '<div style="display:flex;flex-direction:column;gap:20px">'+''.join(x)+'</div>'
def quote(q,who,s=46): return f'<div style="display:flex;flex-direction:column;gap:18px"><p style="margin:0;font-family:Lora,serif;font-style:italic;font-size:{s}px;line-height:1.3">“{q}”</p><span style="font-size:26px;color:#8A90A0">{who}</span></div>'
S='Sumber: YouTube Blog, via PPC Land, Axios, Digital Trends'
s.append(slide(2, H(f'Ada 3 hal yang {HL("berubah")}')
  + stack(item('→','Lagu full AI keluar dari bagi hasil langganan','Perubahannya lagi digulirkan bertahap.',True),
          item('→','Deteksi tiruan suara nyanyi','Mulai digulirkan buat artis yang ikut program.'),
          item('→','Rekomendasi &amp; label','Musik AI asal-asalan dikurangi. Lagu yang AI-nya berperan besar dikasih label.')), S))
s.append(slide(3, H(f'Plot twist: lagunya {HL("nggak dihapus")}')
  + '<div style="display:grid;grid-template-columns:1fr 1fr;gap:24px">'
  + card(lab('DUIT LANGGANAN')+big('Dicoret',64),True) + card(lab('DUIT IKLAN')+big('Masih bisa',64,'#F4F5F8')) + '</div>'
  + quote('Our philosophy is not to de-platform or remove content entirely, but to provide guardrails while allowing potentially new things to grow.','Waleed Diab, YouTube, ke Axios')
  + P('Intinya: nggak diusir, tapi dikasih pagar.',36), 'Sumber: Axios'))
s.append(slide(4, H(f'Terus, yang disebut {HL("full AI")} apa?')
  + stack(card(lab('FULL AI','#2F6BFF')+P('Semua kontennya dibuat AI. Contoh: ketik satu prompt, lagunya tinggal diunduh.',32),True),
          card(lab('SEBAGIAN AI')+P('Contoh: lirik ditulis bareng AI, tapi direkam manusia.',32)),
          card(lab('DIANGGAP BUKAN AI GENERATIF')+P('Auto-Tune buat koreksi nada dan mastering pakai AI.',32)))
  + P('Yang dicoret dari duit langganan: yang full AI.',34), 'Definisi label: YouTube Help Center, via PPC Land'))
s.append(slide(5, H(f'Suaramu ditiru AI? {HL("bisa ketahuan")}')
  + P('YouTube bakal otomatis nyari konten AI yang meniru suara nyanyi artis peserta.',40)
  + card(lab('KALAU KETEMU, ARTISNYA PILIH','#2F6BFF')+'<span style="font-size:52px;font-weight:900;line-height:1.3">Minta dihapus, atau biarin tayang</span>',True)
  + P('Batasannya: baru buat suara nyanyi, dan temuannya belum bisa dimonetisasi sama artis.',32,'#A9AEBB'), S))
s.append(slide(6, H(f'Kenapa sekarang? Lagu AI {HL("membludak")}')
  + P('Gambaran dari platform sebelah, Deezer:',38)
  + card(lab('LAGU AI YANG MASUK PER HARI')+big('Hampir 75 ribu',80)+'<span style="font-size:32px;color:#A9AEBB">lebih dari 44% kiriman harian</span>',True)
  + P('Dan duit langganan itu satu kolam. Makin banyak yang ikut ngambil, makin kecil jatah tiap musisi.',36), 'Angka Deezer (bukan YouTube), via PPC Land'))
s.append(slide(7, H(f'3 pelajaran buat {HL("kreator")}')
  + stack(item('01','AI buat bantu, bukan gantiin semua','Kata YouTube, pakai tools AI buat bantu berkarya bukan berarti kamu nggak layak dibayar.'),
          item('02','Jujur soal pemakaian AI','Kalau distributor nggak ngisi info AI, YouTube bisa nentuin sendiri dari sinyal lain.'),
          item('03','Jangan andelin satu keran duit','Aturan platform bisa berubah kapan aja.')), 'Sumber: Axios, YouTube Help Center via PPC Land'))
s.append(slide(8, H(f'Lagu full AI, {HL("layak dibayar?")}',96)
  + P('Komen <b>LAYAK</b> atau <b>NGGAK</b>, plus alasanmu.',40)
  + '<div style="background:#2F6BFF;border-radius:28px;padding:44px;display:flex;flex-direction:column;gap:12px"><span style="font-size:30px;font-weight:600;color:#DCE6FF">Mau update AI, tech &amp; finance tiap hari?</span><span style="font-size:58px;font-weight:900;letter-spacing:-0.02em;color:#fff">Follow @adamalfarisihehe</span></div>'
  + '<span style="font-size:30px;font-weight:600;color:#A9AEBB">Simpan post ini &amp; kirim ke temen yang suka bikin lagu.</span>',
  'Sumber: YouTube Blog (4 Des 2026), Axios, PPC Land, Digital Trends', geser=False))
for i, h in enumerate(s, 1):
    open(f'{D}/{i:02d}.html', 'w').write(h)
