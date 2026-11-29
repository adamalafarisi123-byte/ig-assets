import asyncio, pathlib, re, sys
from playwright.async_api import async_playwright

SRC = pathlib.Path("/home/claude/ig-assets/tools/template_build.py").read_text()
CSS = re.search(r'CSS = """(.*?)"""', SRC, re.S).group(1)
OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
TOTAL = 7

def frame(n, inner, swipe=True):
    right = '<span class="swipe">GESER &rarr;</span>' if swipe else '<span class="swipe">SAVE &#9733;</span>'
    return f"""<html><head><style>{CSS}</style></head><body><div class="s"><div class="grid"></div>
<div class="top" style="z-index:5"><span>// AI NEWS</span><span>{n:02d} / {TOTAL:02d}</span></div>
{inner}
<div class="bot" style="z-index:5"><span class="handle">@adamalfarisihehe</span>{right}</div></div></body></html>"""

S = []
# 1 HOOK
import base64
IMG = base64.b64encode(open(str(pathlib.Path(__file__).parent.parent / "photos/indonesia-orang-bendera.jpg"),"rb").read()).decode()
S.append(frame(1, f"""
<div style="position:absolute;left:0;top:0;width:1080px;height:940px;background:url(data:image/jpeg;base64,{IMG}) center 30%/cover;filter:saturate(1.05) contrast(1.05)"></div>
<div style="position:absolute;left:0;top:0;width:1080px;height:940px;background:linear-gradient(180deg,rgba(4,6,12,.75) 0%,rgba(4,6,12,0) 18%,rgba(4,6,12,0) 36%,rgba(4,6,12,.6) 55%,rgba(4,6,12,.92) 78%,#04060c 100%),linear-gradient(180deg,rgba(30,90,255,.18),rgba(30,90,255,.18));mix-blend-mode:normal"></div>
<div style="position:absolute;left:0;right:0;top:0;height:940px;box-shadow:inset 0 -2px 0 rgba(95,176,255,0)"></div>
<div style="position:absolute;left:80px;right:80px;bottom:190px">
 <span class="tag">LAPORAN E-CONOMY SEA 2026</span>
 <h1 class="cyan" style="font-size:210px;margin-top:22px;line-height:.95;white-space:nowrap">162 JUTA</h1>
 <h1 style="font-size:84px;margin-top:14px;line-height:1.15">orang Indonesia pakai<br><span style="background:#2f8cff;color:#fff;padding:0 16px;box-shadow:0 0 40px rgba(47,140,255,.8);text-shadow:none">AI tiap bulan</span></h1>
 <p class="body" style="margin-top:28px;font-size:36px">Terbanyak se-Asia Tenggara. Tapi ada <b>satu masalah</b>&hellip;</p>
</div>
<div class="src">Sumber: e-Conomy SEA 2026 (Google, Temasek, Bain) via Suara.com</div>
"""))
# 2 43%
S.append(frame(2, """
<h1 style="font-size:120px;margin-top:150px">Indonesia =<br><span class="neon">rajanya AI</span> di ASEAN</h1>
<div class="card" style="margin-top:70px;display:flex;gap:40px;align-items:center">
 <div class="val cyan" style="font-size:180px;line-height:1">43%</div>
 <p style="font-size:36px;line-height:1.4;color:#dbe7fb">dari <b>seluruh pengguna AI</b> di Asia Tenggara ada di Indonesia.</p>
</div>
<div class="card" style="margin-top:30px;display:flex;gap:40px;align-items:center">
 <div class="val" style="font-size:130px;line-height:1">37%</div>
 <p style="font-size:34px;line-height:1.4;color:#dbe7fb">pemakaian <b>token AI</b> se-Asia Tenggara datang dari kita.</p>
</div>
<div class="src">Sumber: Bain &amp; Company via InvestorTrust (11 Nov 2026)</div>
"""))
# 3 GENAI
S.append(frame(3, """
<div style="margin-top:150px"><span class="tag">GENERATIVE AI</span></div>
<h1 class="cyan" style="font-size:230px;margin-top:40px;line-height:.95">105 JUTA</h1>
<p class="body" style="margin-top:30px">orang Indonesia pakai <b>GenAI</b> kayak ChatGPT, Gemini, Claude.</p>
<div class="card" style="margin-top:60px"><p style="font-size:38px;line-height:1.4;color:#dbe7fb">Itu <b style="color:#5fb0ff">54%</b> dari populasi usia produktif. Lebih dari separuh orang di umur kerja udah nyobain.</p></div>
<div class="src">Sumber: e-Conomy SEA 2026 via Suara.com &amp; InvestorTrust</div>
"""))
# 4 MASALAH
S.append(frame(4, """
<h1 style="font-size:130px;margin-top:190px">Masalahnya&hellip;</h1>
<h1 class="red" style="font-size:240px;margin-top:30px;line-height:.95">80%</h1>
<p class="body" style="margin-top:24px">pemakaian AI kita masih <b>eksploratif</b>: buat terjemahin teks &amp; bikin draf tulisan.</p>
<div class="card" style="margin-top:50px"><p style="font-size:36px;line-height:1.4;color:#dbe7fb">Masih didominasi <b style="color:#5fb0ff">kebutuhan konsumen</b>, belum banyak dipakai buat naikin produktivitas kerja &amp; bisnis.</p></div>
<div class="src">Sumber: Google &amp; Bain via InvestorTrust (11 Nov 2026)</div>
"""))
# 5 PERCAYA
S.append(frame(5, """
<h1 style="font-size:116px;margin-top:150px">Tapi kita makin<br><span class="neon">percaya AI</span></h1>
<div style="display:grid;gap:30px;margin-top:70px">
 <div class="card" style="display:flex;gap:36px;align-items:center"><div class="val cyan" style="font-size:110px;line-height:1;white-space:nowrap">2 / 3</div>
  <p style="font-size:34px;line-height:1.4;color:#dbe7fb">pengguna <b>lebih percaya AI</b> dibanding tahun lalu</p></div>
 <div class="card" style="display:flex;gap:36px;align-items:center"><div class="val cyan" style="font-size:110px;line-height:1;white-space:nowrap">4 / 5</div>
  <p style="font-size:34px;line-height:1.4;color:#dbe7fb">mau nyerahin <b>transaksi &amp; keputusan belanja</b> ke agen AI</p></div>
</div>
<div class="src">Sumber: e-Conomy SEA 2026 via InvestorTrust</div>
"""))
# 6 EKONOMI
S.append(frame(6, """
<div style="margin-top:150px"><span class="tag">KENAPA PENTING?</span></div>
<h1 style="font-size:110px;margin-top:36px">Ekonomi digital RI<br>diproyeksi tembus</h1>
<h1 class="cyan" style="font-size:210px;margin-top:20px;line-height:.95">US$119 M</h1>
<p class="body" style="margin-top:24px">alias <b>119 miliar dolar</b> di 2026, <b>tumbuh 16%</b>. Kuenya makin gede.</p>
<div class="card" style="margin-top:44px"><p style="font-size:34px;line-height:1.4;color:#dbe7fb">Yang bakal dapet potongan paling besar: yang pakai AI buat <b style="color:#5fb0ff">ngasilin</b>, bukan cuma buat <b style="color:#5fb0ff">nanya</b>.</p></div>
<div class="src">Sumber: e-Conomy SEA 2026 via Suara.com (11 Nov 2026)</div>
"""))
# 7 CTA
S.append(frame(7, """
<h1 style="font-size:120px;margin-top:170px">Jangan cuma<br><span class="neon">jadi penonton.</span></h1>
<p class="body" style="margin-top:36px;font-size:40px">Naik level dari <b>"nanya-nanya"</b> ke <b>pakai AI buat kerjaan nyata</b>: jualan, konten, analisis.</p>
<div class="card" style="margin-top:60px;border-color:#3ad6ff;box-shadow:0 0 50px rgba(58,214,255,.3)">
 <p style="font-size:44px;line-height:1.35;font-weight:700">Kamu masuk yang <span class="cyan">80%</span>,<br>atau udah naik level?</p>
</div>
<h1 style="font-size:66px;margin-top:60px">&darr; Komen <span class="cyan">AI buat apa</span></h1>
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
