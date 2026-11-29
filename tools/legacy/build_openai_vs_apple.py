import asyncio, pathlib, re, sys
from playwright.async_api import async_playwright

SRC = pathlib.Path(__file__).with_name("template_build.py").read_text()
CSS = re.search(r'CSS = """(.*?)"""', SRC, re.S).group(1)
OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
PHOTO = sys.argv[2] if len(sys.argv) > 2 else None
TOTAL = 7

def frame(n, inner, swipe=True):
    right = '<span class="swipe">GESER &rarr;</span>' if swipe else '<span class="swipe">SAVE &#9733;</span>'
    return f"""<html><head><style>{CSS}</style></head><body><div class="s"><div class="grid"></div>
<div class="top" style="z-index:5"><span>// AI NEWS</span><span>{n:02d} / {TOTAL:02d}</span></div>
{inner}
<div class="bot" style="z-index:5"><span class="handle">@adamalfarisihehe</span>{right}</div></div></body></html>"""

if PHOTO:
    import base64
    IMG = base64.b64encode(open(PHOTO, "rb").read()).decode()
    photo = f'<div style="position:absolute;left:0;top:0;width:1080px;height:940px;background:url(data:image/jpeg;base64,{IMG}) center 30%/cover;filter:saturate(1.05) contrast(1.05)"></div>'
else:
    photo = """<div style="position:absolute;left:0;top:0;width:1080px;height:940px;background:radial-gradient(600px 420px at 50% 40%,rgba(47,140,255,.35),transparent 70%),linear-gradient(160deg,#0b1f45,#061026 60%,#04060c)">
<div style="position:absolute;inset:0;background-image:linear-gradient(rgba(95,176,255,.16) 1px,transparent 1px),linear-gradient(90deg,rgba(95,176,255,.16) 1px,transparent 1px);background-size:60px 60px"></div>
<div style="position:absolute;left:0;right:0;top:330px;text-align:center;font-family:'DejaVu Sans Mono';font-size:30px;letter-spacing:6px;color:#7fb4ff">[ FOTO MENYUSUL ]</div></div>"""

S = []
# 1 HOOK
S.append(frame(1, photo + """
<div style="position:absolute;left:0;top:0;width:1080px;height:940px;background:linear-gradient(180deg,rgba(4,6,12,.75) 0%,rgba(4,6,12,0) 18%,rgba(4,6,12,0) 36%,rgba(4,6,12,.6) 55%,rgba(4,6,12,.92) 78%,#04060c 100%),linear-gradient(180deg,rgba(30,90,255,.18),rgba(30,90,255,.18))"></div>
<div style="position:absolute;left:80px;right:80px;bottom:190px">
 <span class="tag">PERANG HARDWARE AI</span>
 <h1 class="cyan" style="font-size:210px;margin-top:22px;line-height:.95;white-space:nowrap">100+ FILE</h1>
 <h1 style="font-size:84px;margin-top:14px;line-height:1.15">rahasia bikin OpenAI<br><span style="display:inline-block;margin-top:16px;line-height:1.08;background:#2f8cff;color:#fff;padding:2px 16px 0;box-shadow:0 0 40px rgba(47,140,255,.8);text-shadow:none">gugat balik Apple</span></h1>
 <p class="body" style="margin-top:28px;font-size:36px">Dulu dituduh nyolong. Sekarang <b>gantian nuduh.</b></p>
</div>
<div class="src">Sumber: AFP via Dawn, Latin Times (27&ndash;29 Nov 2026)</div>
"""))
# 2 AWAL
S.append(frame(2, """
<div style="margin-top:150px"><span class="tag">JULI 2026</span></div>
<h1 style="font-size:116px;margin-top:36px">Awalnya <span class="neon">Apple</span><br>yang nuntut duluan</h1>
<p class="body" style="margin-top:36px">Apple gugat OpenAI + <b>2 eks-karyawannya</b> ke pengadilan federal California.</p>
<div class="card" style="margin-top:50px"><p style="font-size:36px;line-height:1.4;color:#dbe7fb">Tuduhannya: bawa <b style="color:#5fb0ff">puluhan file rahasia hardware</b> Apple, plus info soal <b style="color:#5fb0ff">supplier</b>, buat bantu OpenAI bikin perangkat.</p></div>
<div class="src">Sumber: Al Jazeera, Axios (10 Jul 2026)</div>
"""))
# 3 400
S.append(frame(3, """
<h1 style="font-size:110px;margin-top:150px">Banyak orang Apple<br><span class="neon">pindah ke OpenAI</span></h1>
<div class="card" style="margin-top:60px;display:flex;gap:40px;align-items:center">
 <div class="val cyan" style="font-size:170px;line-height:1">400+</div>
 <p style="font-size:34px;line-height:1.4;color:#dbe7fb">eks-karyawan Apple sekarang kerja di OpenAI <b>(klaim Apple)</b></p>
</div>
<div class="card" style="margin-top:30px;display:flex;gap:40px;align-items:center">
 <div class="val" style="font-size:110px;line-height:1;white-space:nowrap">$6,5 M</div>
 <p style="font-size:32px;line-height:1.4;color:#dbe7fb">harga <b>io</b>, startup Jony Ive (desainer iPhone) yang dibeli OpenAI di 2025</p>
</div>
<div class="src">Sumber: Al Jazeera, Axios (Jul 2026)</div>
"""))
# 4 SERANGAN BALIK
S.append(frame(4, """
<div style="margin-top:130px"><span class="tag">27 NOV 2026</span></div>
<h1 style="font-size:116px;margin-top:30px">Serangan balik:<br><span class="neon">12 gugatan</span></h1>
<p class="body" style="margin-top:30px">Kata OpenAI, ada <b>&ldquo;Karyawan X&rdquo;</b> yang gabung dari Apple, kerja ~6 bulan, lalu <b>balik lagi ke Apple</b>.</p>
<div class="card" style="margin-top:44px"><p style="font-size:34px;line-height:1.4;color:#dbe7fb">Sebelum resign, dia diduga kirim <b style="color:#5fb0ff">100+ file</b> soal perangkat OpenAI yang belum rilis ke email &amp; nomor pribadi.</p></div>
<div class="src">Sumber: Latin Times, AFP via Dawn</div>
"""))
# 5 SUPPLIER
S.append(frame(5, """
<h1 style="font-size:112px;margin-top:150px">Tuduhan kedua:<br><span class="neon">supplier ditekan</span></h1>
<div style="display:grid;gap:26px;margin-top:56px">
 <div class="card"><div class="lbl">01</div><p style="font-size:33px;line-height:1.4;color:#dbe7fb">Supplier diminta <b>lapor proyek OpenAI</b> &amp; siapa aja yang ngerjain</p></div>
 <div class="card"><div class="lbl">02</div><p style="font-size:33px;line-height:1.4;color:#dbe7fb">Produksi OpenAI dipindah ke <b>shift malam</b></p></div>
 <div class="card"><div class="lbl">03</div><p style="font-size:33px;line-height:1.4;color:#dbe7fb">1 pabrik <b>batal kerja sama</b> dengan OpenAI</p></div>
</div>
<div class="src">Sumber: Latin Times, AFP via Dawn, BigGo Finance</div>
"""))
# 6 APPLE JAWAB
S.append(frame(6, """
<h1 style="font-size:120px;margin-top:150px">Apple bilang:<br><span class="red">&ldquo;cuma pengalihan&rdquo;</span></h1>
<p class="body" style="margin-top:36px">Apple nyebut gugatan balik ini <b>upaya buat ngalihin perhatian</b> dari kasus mereka. Semua tuduhan, dari dua pihak, <b>belum terbukti.</b></p>
<div class="card" style="margin-top:50px;display:flex;gap:36px;align-items:center">
 <div class="val cyan" style="font-size:96px;line-height:1;white-space:nowrap">JUL 2027</div>
 <p style="font-size:32px;line-height:1.4;color:#dbe7fb">jadwal <b>sidang juri</b>, kecuali mereka damai duluan</p>
</div>
<div class="src">Sumber: AFP via Dawn, Latin Times</div>
"""))
# 7 CTA
S.append(frame(7, """
<h1 style="font-size:116px;margin-top:170px">Perang AI udah<br><span class="neon">pindah ke gadget.</span></h1>
<p class="body" style="margin-top:36px;font-size:40px">Yang direbutin bukan cuma model AI, tapi <b>orang-orang jago</b> &amp; <b>pabrik</b> yang bisa bikin perangkatnya.</p>
<div class="card" style="margin-top:56px;border-color:#3ad6ff;box-shadow:0 0 50px rgba(58,214,255,.3)">
 <p style="font-size:44px;line-height:1.35;font-weight:700">Kalau OpenAI rilis HP/gadget,<br>kamu bakal <span class="cyan">pindah dari iPhone?</span></p>
</div>
<h1 style="font-size:66px;margin-top:56px">&darr; Komen <span class="cyan">tim kamu</span></h1>
<p class="body" style="margin-top:16px;font-size:32px;color:#8fb2df">Follow buat update AI tiap hari.</p>
""", swipe=False))

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width":1080,"height":1350})
        for i, html in enumerate(S, 1):
            await pg.set_content(html)
            await pg.wait_for_timeout(300)
            await pg.screenshot(path=str(OUT / f"{i:02d}.jpg"), type="jpeg", quality=90)
        await b.close()
asyncio.run(main())
print("ok")
