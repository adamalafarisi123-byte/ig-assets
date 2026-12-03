import re, sys
T='tools/style-v3'; O='2026-12-03-gemini-tasks-gratis'; N=7
HL=re.search(r'<span style="(background: #2F6BFF; color[^"]*)"',open(f'{T}/02.html').read()).group(1)
def h(t): return f'<span style="{HL}">{t}</span>'
def doc(body): return f'<!doctype html><html lang="id"><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>{body}</body></html>'
ROOT='width:1080px;height:1350px;box-sizing:border-box;background:#0A0B10;color:#F4F5F8;font-family:Inter,sans-serif;display:flex;flex-direction:column;overflow:hidden'
GESER='<span style="font-size:28px;font-weight:600">Geser <span style="color:#2F6BFF">→</span></span>'
def slide(n,inner,left='',geser=True,gap=44):
    return doc(f'<div style="{ROOT};padding:88px 96px"><div style="display:flex;justify-content:space-between;font-size:26px;font-weight:500;color:#8A90A0"><span>{n:02d} / {N:02d}</span><span>@adamalfarisihehe</span></div><div style="flex-grow:1;display:flex;flex-direction:column;justify-content:center;gap:{gap}px">{inner}</div><div style="display:flex;justify-content:space-between;align-items:center;font-size:22px"><span style="color:#8A90A0">{left}</span>{GESER if geser else ""}</div></div>')
def h2(t,s=82): return f'<h2 style="margin:0;font-size:{s}px;line-height:1.2;font-weight:900;letter-spacing:-0.035em">{t}</h2>'
def p(t,s=36,c='#D5D8E0',w=400): return f'<p style="margin:0;font-size:{s}px;line-height:1.45;color:{c};font-weight:{w}">{t}</p>'
def card(inner,main=False,pad='30px 36px'):
    b='2px solid #2F6BFF' if main else '1px solid #23262F'
    return f'<div style="background:#12141B;border:{b};border-radius:24px;padding:{pad};display:flex;flex-direction:column;gap:10px">{inner}</div>'
def lab(t,c='#8A90A0'): return f'<span style="font-size:26px;font-weight:700;letter-spacing:0.08em;color:{c}">{t}</span>'
def row(k,v): return card(f'<span style="font-size:36px;font-weight:800">{k}</span><span style="font-size:30px;line-height:1.4;color:#A9AEBB">{v}</span>')
def stack(*a,g=20): return f'<div style="display:flex;flex-direction:column;gap:{g}px">{"".join(a)}</div>'

def cover(photo):
    if photo: img=f'<img src="{photo}" style="width:1080px;height:600px;object-fit:cover;object-position:center 30%;display:block">'
    else: img='<div style="width:1080px;height:600px;background:#1A1D26;display:flex;align-items:center;justify-content:center;font-size:44px;font-weight:800;letter-spacing:0.1em;color:#5C6272">FOTO MENYUSUL</div>'
    chip='background:rgba(10,11,16,0.6);padding:8px 16px;border-radius:8px'
    return doc(f'<div style="{ROOT}"><div style="position:relative;width:1080px;height:757px;flex-shrink:0">{img}<div style="position:absolute;left:0;top:400px;width:1080px;height:201px;background:linear-gradient(to bottom,rgba(10,11,16,0),#0A0B10)"></div><div style="position:absolute;top:72px;left:96px;right:96px;display:flex;justify-content:space-between;font-size:26px;font-weight:600"><span style="{chip}">01 / {N:02d}</span><span style="{chip}">@adamalfarisihehe</span></div></div><div style="flex-grow:1;margin-top:-120px;position:relative;padding:0 96px 80px;display:flex;flex-direction:column;gap:28px"><div style="align-self:flex-start;font-size:24px;font-weight:600;letter-spacing:0.12em;border:2px solid #2F6BFF;background:#0A0B10;border-radius:999px;padding:10px 24px">UPDATE AI · GOOGLE GEMINI</div><h1 style="margin:0;font-size:76px;line-height:1.2;font-weight:900;letter-spacing:-0.035em">Agen AI Gemini yang tadinya berbayar, {h("sekarang gratis")}</h1>{p("Dibuka ke 190 negara &amp; wilayah. Kamu kasih tugas, dia kerjain di belakang layar.",30,"#A9AEBB")}<div style="flex-grow:1"></div><div style="display:flex;justify-content:space-between;align-items:center;font-size:28px;font-weight:600"><span style="color:#8A90A0">Namanya: Gemini Tasks</span>{GESER}</div></div></div>')

S={}
S[2]=slide(2, h2(f'Bedanya sama {h("chat biasa?")}')
 +stack(card(lab('CHAT')+p('Kamu tanya, dia jawab.',42,'#F4F5F8',700)),
        card(lab('TASK','#2F6BFF')+p('Kamu kasih target, dia ngerjain langkah demi langkah di background, lalu ngabarin kalau ada update.',40,'#F4F5F8',700),True),g=24)
 +p('Dulu namanya Gemini Spark, diumumkan di Google I/O Mei 2026. Sekarang jadi “Tasks”.',32,'#A9AEBB'),'Sumber: 9to5Google, 2 Des 2026')
S[3]=slide(3, h2(f'Bisa disuruh {h("ngapain aja?")}')
 +stack(row('Beresin inbox','Rangkum atau arsipkan newsletter, unsubscribe milis, bikin daftar yang urgent.'),
        row('Pantau harga','Kabari kalau tiket pesawat atau hotel turun sesuai budget kamu.'),
        row('Riset','Hasilnya bisa jadi PDF, dokumen, spreadsheet, atau slide, lengkap dengan sumber.'))
 +p('Bisa nyambung ke Gmail, Drive, Calendar, dan app Google lain kalau kamu izinkan.',32,'#A9AEBB'),'Sumber: 9to5Google, AlphaSignal')
S[4]=slide(4, h2(f'Versi gratisnya dapet {h("seberapa?")}')
 +card(lab('TUGAS JALAN BERSAMAAN')+'<span style="font-size:280px;line-height:1.05;font-weight:900;letter-spacing:-0.05em;color:#2F6BFF">15</span>'+p('maksimal dalam satu waktu',34,'#A9AEBB'),True,'48px 44px')
 +p('Tugas juga bisa dijadwalkan. Paket Google AI berbayar dapat jatah pemakaian lebih tinggi.',36),'Sumber: Google Gemini Apps Help')
S[5]=slide(5, h2(f'Tapi cek dulu {h("syaratnya.")}')
 +stack(row('Umur 18+, akun pribadi','Akun kerja atau sekolah belum bisa.'),
        row('History harus aktif','Pastikan riwayat aktivitas Gemini nyala.'),
        row('Belum semua negara','Eropa (EEA), Inggris, Swiss, dan Nigeria dikecualikan. Indonesia nggak ada di daftar itu.'))
 +card(lab('CARA CEK','#2F6BFF')+p('Buka gemini.google.com, cari tombol “Task” di bawah kolom chat. Belum muncul? Rilisnya bertahap.',32),True),'Sumber: Google Help, Android Headlines')
def num(n,a,b): return card(f'<div style="display:flex;gap:28px"><span style="font-size:44px;font-weight:900;color:#2F6BFF">{n}</span><div style="display:flex;flex-direction:column;gap:8px"><span style="font-size:34px;font-weight:800;line-height:1.25">{a}</span><span style="font-size:28px;line-height:1.4;color:#A9AEBB">{b}</span></div></div>')
S[6]=slide(6, h2(f'3 hal sebelum {h("kamu coba.")}',80)
 +stack(num('01','Mulai dari tugas receh.','Rangkum email dulu, jangan langsung urusan duit.'),
        num('02','Baca sebelum klik setuju.','Gemini dirancang minta konfirmasi dulu sebelum kirim pesan, hapus data, atau bayar.'),
        num('03','Kasih akses seperlunya.','Fitur ini masih eksperimental. Kalau menyangkut data sensitif, awasi sendiri.')),'Sumber: Google Help, AlphaSignal')
S[7]=slide(7, h2(f'Tugas apa yang mau kamu {h("lempar ke AI?")}',92)
 +p('Tulis di komentar: beresin email, pantau tiket murah, atau riset tugas kuliah?',38)
 +'<div style="background:#2F6BFF;border-radius:28px;padding:44px;display:flex;flex-direction:column;gap:12px"><span style="font-size:30px;font-weight:600;color:#DCE6FF">Mau update AI, tech &amp; finance tiap hari?</span><span style="font-size:58px;font-weight:900;letter-spacing:-0.02em">Follow @adamalfarisihehe</span></div>'
 +p('Simpan post ini &amp; kirim ke temen yang inbox-nya numpuk.',30,'#A9AEBB',600),'Sumber: Google Gemini Apps Help, 9to5Google, Android Headlines, AlphaSignal',False)

photo=sys.argv[1] if len(sys.argv)>1 else None
open(f'{O}/01.html','w').write(cover(photo))
for k,v in S.items(): open(f'{O}/{k:02d}.html','w').write(v)
