import sys, os
D='2026-12-05-microsoft-buyout-60rb'
def hl(t): return f'<span style="background:#2F6BFF;color:#FFF;font-weight:900;text-transform:uppercase;letter-spacing:-0.04em;padding:2px 18px 6px;border-radius:10px;box-shadow:inset 0 3px 0 rgba(255,255,255,.22),inset 0 -4px 0 rgba(0,0,0,.18);text-shadow:0 3px 8px rgba(0,0,0,.35);-webkit-box-decoration-break:clone;box-decoration-break:clone">{t}</span>'
HEAD='<!doctype html><html lang="id"><head><meta charset="utf-8"><style>body{margin:0}</style></head><body>'
BASE='width:1080px;height:1350px;box-sizing:border-box;background:#0A0B10;color:#F4F5F8;font-family:Inter,sans-serif;display:flex;flex-direction:column;overflow:hidden'
NEXT='<span style="font-size:28px;font-weight:600;white-space:nowrap">Geser <span style="color:#2F6BFF">→</span></span>'
def h2(t,s=84): return f'<h2 style="margin:0;font-size:{s}px;line-height:1.18;font-weight:900;letter-spacing:-0.035em">{t}</h2>'
def p(t,s=35,c='#D5D8E0'): return f'<p style="margin:0;font-size:{s}px;line-height:1.45;color:{c}">{t}</p>'
def card(inner,blue=False):
    b='2px solid #2F6BFF' if blue else '1px solid #23262F'
    return f'<div style="background:#12141B;border:{b};border-radius:24px;padding:34px 36px;display:flex;flex-direction:column;gap:12px">{inner}</div>'
def label(t,c='#8A90A0'): return f'<span style="font-size:24px;font-weight:700;color:{c};letter-spacing:.06em">{t}</span>'
def big(t,s=68,c='#F4F5F8'): return f'<span style="font-size:{s}px;line-height:1.05;font-weight:900;letter-spacing:-0.035em;color:{c}">{t}</span>'
def row(n,t): return f'<div style="display:flex;justify-content:space-between;align-items:center;gap:20px;background:#12141B;border:1px solid #23262F;border-radius:20px;padding:26px 34px"><span style="font-size:34px;font-weight:600;color:#D5D8E0">{n}</span><span style="font-size:48px;font-weight:900;color:#2F6BFF;white-space:nowrap">{t}</span></div>'
def col(x,g=16): return f'<div style="display:flex;flex-direction:column;gap:{g}px">{x}</div>'
def page(i,body,note='',nxt=True):
    return f'{HEAD}<div style="{BASE};padding:88px 96px"><div style="display:flex;justify-content:space-between;font-size:26px;font-weight:500;color:#8A90A0"><span>{i:02d} / 08</span><span>@adamalfarisihehe</span></div><div style="flex-grow:1;display:flex;flex-direction:column;justify-content:center;gap:40px">{body}</div><div style="display:flex;justify-content:space-between;align-items:center;gap:24px"><span style="font-size:22px;color:#8A90A0">{note}</span>{NEXT if nxt else ""}</div></div></body></html>'
def cover(photo=None):
    if photo: img=f'<img src="{photo}" style="width:1080px;height:520px;object-fit:cover;object-position:center 20%;display:block">'
    else: img='<div style="width:1080px;height:520px;background:#1A1D26;display:flex;align-items:center;justify-content:center;font-size:48px;font-weight:800;letter-spacing:.12em;color:#5C6372">FOTO MENYUSUL</div>'
    tag='<span style="background:rgba(10,11,16,.6);padding:8px 16px;border-radius:8px">'
    return f'{HEAD}<div style="{BASE}"><div style="position:relative;width:1080px;height:640px;flex-shrink:0">{img}<div style="position:absolute;left:0;right:0;top:240px;height:281px;background:linear-gradient(to bottom,rgba(10,11,16,0),#0A0B10)"></div><div style="position:absolute;top:64px;left:80px;right:80px;display:flex;justify-content:space-between;font-size:30px;font-weight:600">{tag}01 / 08</span>{tag}@adamalfarisihehe</span></div></div><div style="flex-grow:1;margin-top:-90px;position:relative;padding:0 80px 64px;display:flex;flex-direction:column;gap:26px"><div style="align-self:flex-start;font-size:30px;font-weight:700;letter-spacing:.12em;background:#0A0B10;border:2px solid #2F6BFF;border-radius:999px;padding:10px 24px">KERJA DI ERA AI · $MSFT</div><h1 style="margin:0;font-size:94px;line-height:1.22;font-weight:900;letter-spacing:-0.035em">Microsoft tawarin 60.000 karyawan {hl("buat resign")}</h1>{p("Bukan PHK. Mereka sendiri yang milih: ambil paket, atau tetap tinggal.",40)}<div style="flex-grow:1"></div><div style="display:flex;justify-content:space-between;font-size:34px;font-weight:600"><span style="color:#8A90A0">Kalau kamu, pilih mana?</span><span>Geser <span style="color:#2F6BFF">→</span></span></div></div></div></body></html>'
def quote(q,who,s=48): return col(f'<p style="margin:0;font-family:Lora,serif;font-style:italic;font-size:{s}px;line-height:1.25">{q}</p><span style="font-size:26px;color:#8A90A0">{who}</span>',14)
def les(n,t,d): return f'<div style="display:flex;gap:28px;background:#12141B;border:1px solid #23262F;border-radius:20px;padding:32px 34px"><span style="font-size:44px;font-weight:900;color:#2F6BFF;line-height:1.1">{n}</span><div style="display:flex;flex-direction:column;gap:8px"><span style="font-size:34px;font-weight:800;line-height:1.25">{t}</span><span style="font-size:28px;line-height:1.4;color:#A9AEBB">{d}</span></div></div>'
S=[cover(sys.argv[1] if len(sys.argv)>1 else None)]
S.append(page(2, h2("Yang ditawarin "+hl("bukan sedikit."))
 + card(label("KARYAWAN YANG BOLEH DAFTAR")+big("±60.000",140,"#2F6BFF")+p("sekitar <b>1 dari 4</b> dari total 223.000 karyawan",34),True)
 + card(label("BERLAKU DI")+p("Amerika Serikat, Kanada, Inggris, dan India. Cuma tim tertentu, sampai level jabatan tertentu.",34))
 + p("Namanya <b>Voluntary Exit Offer</b>: tawaran keluar secara sukarela."), "Jumlah karyawan per 30 Juni 2026"))
S.append(page(3, h2("Kalau diambil, "+hl("dapat apa?"))
 + col(les("✓","Pesangon standar Microsoft","Gaji pokok, makin besar sesuai masa kerja dan level.")+les("✓","Saham tetap vesting","Jatah saham masih cair untuk periode tertentu.")+les("✓","Asuransi kesehatan","Masih ditanggung sementara, plus bantuan transisi karier."),20)
 + '<div style="display:grid;grid-template-columns:1fr 1fr;gap:24px">'+card(label("BATAS MILIH (AS)")+big("9 Des",72,"#2F6BFF"),True)+card(label("HARI TERAKHIR")+big("31 Des",72))+'</div>', "Sumber: GeekWire, CNBC via StockAnalysis"))
S.append(page(4, h2("Plot twist: perusahaannya "+hl("lagi cuan."))
 + card(label("PENDAPATAN 1 KUARTAL (JUL–SEP 2026)")+big("$92,3 M",132,"#2F6BFF")+p("naik <b>19%</b> dibanding tahun lalu",36),True)
 + card(label("BISNIS CLOUD AZURE")+big("+48%",84))
 + p("Tapi Juli kemarin Microsoft juga sempat PHK sekitar <b>4.800 orang</b>."), "M = miliar (USD) · Sumber: Microsoft, GeekWire"))
S.append(page(5, h2("Jadi ini "+hl("gara-gara AI?"))
 + card(label("KATA MICROSOFT")+p("Bukan. AI disebut <b>bukan pendorong</b> tawaran ini, dan ini bukan tanda mereka butuh lebih sedikit karyawan.",36))
 + card(label("KATA ANALIS GARTNER","#2F6BFF")+p("Ini tanda pergeseran ke cara mengatur tenaga kerja yang lebih sering berubah di <b>era AI</b>. Tujuannya juga mengalihkan talenta dan modal ke AI.",36),True)
 + p("Dua versi. Yang jelas, peta kerjanya lagi digambar ulang."), "Sumber: Forbes, CNBC via StockAnalysis · diringkas"))
S.append(page(6, h2("Posisi yang kosong "+hl("belum tentu diisi."),80).replace("line-height:1.18","line-height:1.28")
 + quote("“In some cases, we may backfill a role; in others we may redesign the role, reprioritize, or reassign the work.”","Amy Coleman, Chief People Officer Microsoft",46)
 + p("Artinya: ada yang diganti orang baru, ada yang perannya dirombak, ada yang tugasnya dibagi ulang.",34)
 + '<div style="display:grid;grid-template-columns:1fr 1fr;gap:24px">'+card(label("PERKIRAAN YANG AMBIL")+big("&lt;5%",84,"#2F6BFF")+p("di bawah ±3.000 orang",28),True)+card(label("PROGRAM SEBELUMNYA")+big("±30%",84)+p("program pensiun dini, beda paket &amp; syarat",28))+'</div>', "Sumber: CNBC via StockAnalysis, GeekWire"))
S.append(page(7, h2("3 pelajaran buat "+hl("kamu yang kerja"),80)
 + col(les("01","Kantor cuan pun bisa berubah.","Laporan keuangan bagus bukan jaminan peranmu tetap sama.")+les("02","Hitung dulu sebelum ambil paket.","Cek dana darurat, asuransi, dan rencana setelah keluar.")+les("03","Siapin “plan B” dari sekarang.","Rapikan portofolio, perluas jaringan, latih pakai AI."),20)))
S.append(page(8, h2("Kalau kantormu nawarin, "+hl("kamu ambil?"),96)
 + p("Komen <b>AMBIL</b> atau <b>STAY</b>, plus alasannya.",40)
 + '<div style="background:#2F6BFF;border-radius:28px;padding:44px;display:flex;flex-direction:column;gap:12px"><span style="font-size:30px;font-weight:600;color:#DCE6FF">Mau update AI, tech &amp; finance tiap hari?</span><span style="font-size:58px;font-weight:900;letter-spacing:-0.02em">Follow @adamalfarisihehe</span></div>'
 + '<span style="font-size:30px;font-weight:600;color:#A9AEBB">Simpan post ini &amp; kirim ke temen kantormu.</span>', "Sumber: GeekWire, CNBC, StockAnalysis, Forbes, Microsoft", False))
os.makedirs(D,exist_ok=True)
for i,s in enumerate(S,1):
    open(f'{D}/{i:02d}.html','w').write(s)
