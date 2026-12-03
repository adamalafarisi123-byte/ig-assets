D='2026-12-04-wef-kerja-2032'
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
    return f'{HEAD}<div style="{BASE}"><div style="position:relative;width:1080px;height:640px;flex-shrink:0">{img}<div style="position:absolute;left:0;right:0;top:240px;height:281px;background:linear-gradient(to bottom,rgba(10,11,16,0),#0A0B10)"></div><div style="position:absolute;top:64px;left:80px;right:80px;display:flex;justify-content:space-between;font-size:30px;font-weight:600">{tag}01 / 08</span>{tag}@adamalfarisihehe</span></div></div><div style="flex-grow:1;margin-top:-90px;position:relative;padding:0 80px 64px;display:flex;flex-direction:column;gap:26px"><div style="align-self:flex-start;font-size:30px;font-weight:700;letter-spacing:.12em;background:#0A0B10;border:2px solid #2F6BFF;border-radius:999px;padding:10px 24px">MASA DEPAN KERJA · WEF</div><h1 style="margin:0;font-size:94px;line-height:1.22;font-weight:900;letter-spacing:-0.035em">217 juta kerjaan baru, tapi {hl("1 dari 7 ketinggalan")}</h1>{p("Proyeksi World Economic Forum soal kerja di era AI sampai 2032.",40)}<div style="flex-grow:1"></div><div style="display:flex;justify-content:space-between;font-size:34px;font-weight:600"><span style="color:#8A90A0">Cek posisi kerjaanmu</span><span>Geser <span style="color:#2F6BFF">→</span></span></div></div></div></body></html>'
S=[cover()]
S.append(page(2, h2("Kabar baiknya: kerjaan "+hl("nambah, bukan habis."))
 + '<div style="display:grid;grid-template-columns:1fr 1fr;gap:24px">'+card(label("MUNCUL")+big("217 jt"))+card(label("HILANG")+big("128 jt"))+'</div>'
 + card(label("SELISIH BERSIH SAMPAI 2032")+big("+89 juta",120,"#2F6BFF"),True)
 + card(label("PLOT TWIST","#2F6BFF")+p("Khusus efek AI, hasilnya hampir impas: sekitar <b>19 juta</b> kerjaan tercipta, <b>18 juta</b> tergusur.",32)),
 "Perkiraan global, survei 1.500+ perusahaan"))
S.append(page(3, h2("Yang paling "+hl("terancam turun."))
 + col(row("Kasir","−11 juta")+row("Petugas pencatat stok","−5 juta")+row("Asisten administrasi","−5 juta")+row("Web developer","−22%")+row("Software tester","−16%"))
 + p("Iya, kerjaan IT juga ada di daftar. “Bisa ngoding” aja belum tentu aman."), "Proyeksi global sampai 2032"))
S.append(page(4, h2("Yang paling banyak "+hl("nambah orang."))
 + col(row("Pekerja pertanian","+12 juta")+row("Pekerja konstruksi","+10 juta")+row("Perawat","+8 juta"))
 + card(label("TUMBUH PALING CEPAT","#2F6BFF")+p("Spesialis AI &amp; machine learning, insinyur energi surya, dan insinyur lingkungan.",36),True)
 + p("Bukan cuma kerjaan depan laptop yang punya masa depan."), "Proyeksi global sampai 2032"))
dots=''.join(f'<div style="height:34px;border-radius:7px;background:{c}"></div>' for c in ['#2A2E39']*36+['#9DB8FF']*31+['#2F6BFF']*19+['#FF5A5F']*14)
def leg(c,n,t): return f'<div style="display:flex;gap:22px;align-items:center;font-size:32px;color:#D5D8E0"><span style="width:30px;height:30px;border-radius:7px;background:{c};flex-shrink:0"></span><b style="font-size:40px;min-width:56px">{n}</b><span>{t}</span></div>'
S.append(page(5, h2("Kalau pekerja dunia "+hl("cuma 100 orang"),76)
 + f'<div style="display:grid;grid-template-columns:repeat(20,1fr);gap:9px">{dots}</div>'
 + col(leg('#2A2E39',36,'gak perlu pelatihan')+leg('#9DB8FF',31,'di-upskill di posisi sekarang')+leg('#2F6BFF',19,'dilatih ulang / pindah peran')+leg('#FF5A5F',14,'kemungkinan <b>gak dapat</b> pelatihan'),20)
 + p("14 orang itu = 1 dari 7. Di laporan 2025 angkanya 11.",36), "Kebutuhan pelatihan sampai 2032"))
S.append(page(6, h2("Skill inti nomor 1: "+hl("melek AI."))
 + '<div style="display:grid;grid-template-columns:1fr 1fr;gap:24px">'+card(big("40%",96,"#2F6BFF")+p("skill inti di kerjaan diperkirakan berubah",30),True)+card(big("7/10",96)+p("skill inti teratas justru <b>non-teknis</b>",30))+'</div>'
 + p("Contohnya: kreativitas, berpikir analitis, kepemimpinan, dan kolaborasi.")
 + col('<p style="margin:0;font-family:Lora,serif;font-style:italic;font-size:54px;line-height:1.2">“Every job is becoming a new job.”</p><span style="font-size:26px;color:#8A90A0">Dan Shapero, CEO LinkedIn · artinya: semua kerjaan lagi jadi kerjaan baru</span>',12), "Proyeksi sampai 2032"))
def les(n,t,d): return f'<div style="display:flex;gap:28px;background:#12141B;border:1px solid #23262F;border-radius:20px;padding:32px 34px"><span style="font-size:44px;font-weight:900;color:#2F6BFF;line-height:1.1">{n}</span><div style="display:flex;flex-direction:column;gap:8px"><span style="font-size:34px;font-weight:800;line-height:1.25">{t}</span><span style="font-size:28px;line-height:1.4;color:#A9AEBB">{d}</span></div></div>'
S.append(page(7, h2("3 hal yang bisa<br>"+hl("kamu mulai"),80)
 + col(les("01","Pakai AI di kerjaan nyata.","Pilih 1 tugas rutin, coba kerjain bareng AI minggu ini.")+les("02","Asah skill yang “manusia banget”.","Ide, cara mikir, komunikasi, dan kerja tim.")+les("03","Jangan nunggu pelatihan kantor.","Sisihkan waktu belajar sendiri, sedikit tapi rutin."),20)))
S.append(page(8, h2("Kerjaanmu aman "+hl("sampai 2032?"),96)
 + p("Komen kerjaan atau jurusanmu, plus skill yang lagi kamu pelajari.",38)
 + '<div style="background:#2F6BFF;border-radius:28px;padding:44px;display:flex;flex-direction:column;gap:12px"><span style="font-size:30px;font-weight:600;color:#DCE6FF">Mau update AI, tech &amp; finance tiap hari?</span><span style="font-size:58px;font-weight:900;letter-spacing:-0.02em">Follow @adamalfarisihehe</span></div>'
 + p("Simpan post ini &amp; kirim ke temen yang masih santai.",30,"#A9AEBB"),
 "Sumber: World Economic Forum, Future of Jobs Report 2027 (Des 2026)", False))
for i,h in enumerate(S,1): open(f'{D}/{i:02d}.html','w').write(h)
