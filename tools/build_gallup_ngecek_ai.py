import os, sys
# Pakai helper & layout dari build_microsoft_buyout.py (semua definisi sebelum daftar slide)
src = open('tools/build_microsoft_buyout.py').read()
exec(src[:src.index("S=[cover")])
D='2026-12-05-gallup-ai-ngecek-ulang'

def cover2(photo=None):
    h = cover(photo)
    a = h.index('<div style="align-self:flex-start;font-size:30px'); b = h.index('<div style="flex-grow:1"></div>', a)
    mid = ('<div style="align-self:flex-start;font-size:30px;font-weight:700;letter-spacing:.12em;background:#0A0B10;border:2px solid #2F6BFF;border-radius:999px;padding:10px 24px">KERJA PAKAI AI · SURVEI GALLUP</div>'
           f'<h1 style="margin:0;font-size:94px;line-height:1.22;font-weight:900;letter-spacing:-0.035em">Pakai AI biar cepat, malah sibuk {hl("ngecek ulang")}</h1>'
           + p("1 dari 5 pengguna rutin AI bilang waktu ngoreksinya nambah.", 40))
    return (h[:a] + mid + h[b:]).replace("Kalau kamu, pilih mana?", "Kamu ngerasain juga?")

_h2=h2
def h2(t,s=84): return _h2(t,s).replace("line-height:1.18","line-height:1.28")
S=[cover2(sys.argv[1] if len(sys.argv)>1 else None)]
S.append(page(2, h2("Yang disurvei "+hl("nggak sedikit."))
 + card(label("PEKERJA DI AMERIKA SERIKAT")+big("21.648",140,"#2F6BFF")+p("disurvei Gallup, termasuk soal pemakaian AI di kerjaan",34),True)
 + col(row("Pakai AI, walau jarang","53%")+row("Rutin (mingguan / lebih)","32%")+row("Tiap hari","16%"),18), "Data kuartal 3 2026 · Sumber: Gallup via Fast Company"))
S.append(page(3, h2("Kabar baiknya, "+hl("emang hemat."))
 + p("Pengguna rutin yang bilang waktunya <b>berkurang</b> buat:",36)
 + col(row("Cari &amp; kumpulin info","52%")+row("Nulis &amp; bikin draf","47%")+row("Analisis data","38%"),20)
 + p("Jadi AI-nya kepakai. Tapi ceritanya belum selesai."), "Sumber: Gallup via Fast Company, Digital Trends"))
S.append(page(4, h2("Plot twist: ada kerjaan "+hl("yang nambah."),80)
 + card(label("NGECEK &amp; NGOREKSI HASIL AI")+big("21%",150,"#2F6BFF")+p("pengguna rutin bilang waktunya <b>bertambah</b>",36),True)
 + card(label("BELAJAR TOOL / SKILL BARU")+big("21%",84)+p("juga bilang waktunya bertambah",30))
 + p("Biar adil: <b>23%</b> bilang waktu ngoreksinya justru berkurang. Jadi nggak semua ngalamin.",34), "Sumber: Gallup via Digital Trends, Magica"))
S.append(page(5, h2("Yang ini "+hl("hampir nggak berubah."),80)
 + p("Pengguna rutin yang bilang waktunya <b>sama aja</b>:",36)
 + col(row("Rapat","83%")+row("Urus klien / pelanggan","82%")+row("Kolaborasi sama rekan","78%"),20)
 + p("AI bisa bantu nulis. Rapat sejam tetap sejam."), "Sumber: Gallup via Digital Trends, Magica"))
S.append(page(6, h2("Dan ekspektasinya "+hl("ikut naik."))
 + card(label("PENGGUNA RUTIN")+big("36%",140,"#2F6BFF")+p("setuju AI bikin <b>target hasil harian</b> jadi lebih tinggi",36),True)
 + card(label("MERASA TERTEKAN BUAT NGIKUTIN AI")+'<div style="display:grid;grid-template-columns:1fr 1fr;gap:24px">'+col(big("33%",84)+p("pengguna rutin",30),6)+col(big("17%",84)+p("yang jarang pakai",30),6)+'</div>'), "Sumber: Gallup via Digital Trends, Magica"))
S.append(page(7, h2("3 cara biar nggak "+hl("kerja dobel"),80)
 + col(les("01","Kasih konteks dari awal.","Tulis tujuan, pembaca, format, dan contoh hasil yang kamu mau.")+les("02","Cek yang paling rawan.","Angka, nama, tanggal, dan sumber. Buka sumber aslinya.")+les("03","Bandingin waktunya.","Kalau ngoreksi lebih lama dari ngerjain sendiri, ganti cara."),20), "Tips tambahan, bukan bagian dari survei"))
S.append(page(8, h2("Buat kamu, AI itu "+hl("hemat waktu?"),96)
 + p("Komen <b>HEMAT</b> atau <b>DOBEL</b>, plus kerjaanmu apa.",40)
 + '<div style="background:#2F6BFF;border-radius:28px;padding:44px;display:flex;flex-direction:column;gap:12px"><span style="font-size:30px;font-weight:600;color:#DCE6FF">Mau update AI, tech &amp; finance tiap hari?</span><span style="font-size:58px;font-weight:900;letter-spacing:-0.02em">Follow @adamalfarisihehe</span></div>'
 + '<span style="font-size:30px;font-weight:600;color:#A9AEBB">Simpan post ini &amp; kirim ke temen yang kerja pakai AI.</span>', "Sumber: Gallup via Fast Company, Digital Trends, Magica", False))
os.makedirs(D,exist_ok=True)
for i,s in enumerate(S,1):
    open(f'{D}/{i:02d}.html','w').write(s)
