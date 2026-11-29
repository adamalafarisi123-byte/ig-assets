import asyncio, pathlib
from playwright.async_api import async_playwright

OUT = pathlib.Path(__file__).parent / "out"
OUT.mkdir(exist_ok=True)
TOTAL = 7

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;overflow:hidden;background:#04060c;font-family:'Inter',sans-serif;color:#e9f1ff}
.s{position:relative;width:1080px;height:1350px;padding:90px 80px;overflow:hidden;
 background:radial-gradient(900px 700px at 85% 0%,rgba(30,120,255,.28),transparent 60%),
 radial-gradient(700px 600px at 0% 100%,rgba(0,200,255,.14),transparent 60%),#04060c}
.grid{position:absolute;inset:0;background-image:linear-gradient(rgba(80,150,255,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(80,150,255,.07) 1px,transparent 1px);background-size:60px 60px;mask-image:linear-gradient(180deg,#000 0%,transparent 85%)}
.top{position:absolute;top:56px;left:80px;right:80px;display:flex;justify-content:space-between;font-family:'DejaVu Sans Mono',monospace;font-size:24px;color:#7fb4ff;letter-spacing:2px}
.bot{position:absolute;bottom:56px;left:80px;right:80px;display:flex;justify-content:space-between;align-items:center;font-family:'DejaVu Sans Mono',monospace;font-size:24px;color:#7fb4ff}
.handle{color:#e9f1ff;font-family:'Inter';font-weight:700;font-size:28px}
.swipe{border:2px solid #2f8cff;padding:10px 22px;border-radius:40px;color:#bfe0ff;box-shadow:0 0 20px rgba(47,140,255,.5)}
.tag{display:inline-block;font-family:'DejaVu Sans Mono',monospace;font-size:26px;color:#04060c;background:#3ad6ff;padding:8px 18px;border-radius:6px;letter-spacing:2px;box-shadow:0 0 30px rgba(58,214,255,.6)}
h1{font-family:'Anton';font-weight:400;text-transform:uppercase;line-height:.98;letter-spacing:1px}
.neon{color:#5fb0ff;text-shadow:0 0 18px rgba(47,140,255,.9),0 0 50px rgba(47,140,255,.6)}
.cyan{color:#3ad6ff;text-shadow:0 0 18px rgba(58,214,255,.8),0 0 45px rgba(58,214,255,.5)}
.red{color:#ff4d6d;text-shadow:0 0 18px rgba(255,77,109,.7),0 0 45px rgba(255,77,109,.4)}
p.body{font-size:38px;line-height:1.4;color:#c9d8f0}
p.body b{color:#fff}
.src{position:absolute;bottom:120px;left:80px;font-family:'DejaVu Sans Mono',monospace;font-size:19px;color:#5a7399}
.card{border:1.5px solid rgba(95,176,255,.45);background:linear-gradient(135deg,rgba(47,140,255,.12),rgba(4,6,12,.6));border-radius:22px;padding:34px 38px;box-shadow:0 0 40px rgba(47,140,255,.15) inset}
.lbl{font-family:'DejaVu Sans Mono',monospace;font-size:22px;color:#7fb4ff;letter-spacing:2px;margin-bottom:10px}
.val{font-family:'Anton';font-size:58px;text-transform:uppercase}
"""

def frame(n, inner, swipe=True):
    right = '<span class="swipe">GESER &rarr;</span>' if swipe else '<span class="swipe">SAVE &#9733;</span>'
    return f"""<html><head><style>{CSS}</style></head><body><div class="s"><div class="grid"></div>
<div class="top"><span>// AI NEWS</span><span>{n:02d} / {TOTAL:02d}</span></div>
{inner}
<div class="bot"><span class="handle">@adamalfarisihehe</span>{right}</div></div></body></html>"""

slides = []

# 1 HOOK
slides.append(frame(1, """
<div style="margin-top:150px"><span class="tag">BREAKING &middot; IPO</span></div>
<h1 style="font-size:104px;margin-top:40px">Perusahaan di balik<br><span class="neon">Claude</span> baru aja IPO&hellip;</h1>
<p class="body" style="margin-top:50px">dan langsung dinilai</p>
<h1 class="cyan" style="font-size:250px;margin-top:6px">$1,2 T</h1>
<p class="body" style="margin-top:10px;font-size:34px;color:#8fb2df">alias <b>1,2 TRILIUN DOLAR</b>. Kok bisa?</p>
"""))

# 2 SIAPA
slides.append(frame(2, """
<h1 style="font-size:130px;margin-top:170px">Siapa sih<br><span class="neon">Anthropic?</span></h1>
<p class="body" style="margin-top:36px">Perusahaan AI yang bikin <b>Claude</b>, saingan langsung ChatGPT.</p>
<div style="display:grid;gap:26px;margin-top:56px">
 <div class="card"><div class="lbl">BERDIRI</div><div class="val cyan">2021</div></div>
 <div class="card"><div class="lbl">FOUNDER</div><div class="val">Dario &amp; Daniela Amodei</div>
  <p style="font-size:28px;color:#9fb8dc;margin-top:8px">Kakak-adik, bareng kolega eks-OpenAI</p></div>
</div>
"""))

# 3 GROWTH
bars = [("2023","$41 jt",41),("2024","$386 jt",386),("2025","$4,58 M",4585)]
mx = 4585
bh = ""
for yr, lab, v in bars:
    h = max(16, int(470 * v / mx))
    bh += f"""<div style="display:flex;flex-direction:column;align-items:center;justify-content:flex-end;width:240px">
<div style="font-family:Anton;font-size:52px;margin-bottom:14px" class="{'cyan' if v==mx else ''}">{lab}</div>
<div style="width:200px;height:{h}px;border-radius:14px 14px 4px 4px;background:linear-gradient(180deg,#3ad6ff,#1d5fd6);box-shadow:0 0 40px rgba(47,140,255,.7)"></div>
<div style="font-family:'DejaVu Sans Mono';font-size:28px;color:#7fb4ff;margin-top:16px">{yr}</div></div>"""
slides.append(frame(3, f"""
<h1 style="font-size:110px;margin-top:130px">Pendapatannya<br><span class="neon">naik gila-gilaan</span></h1>
<p class="body" style="margin-top:24px">Naik <b>100x lebih</b> cuma dalam 2 tahun.</p>
<div style="display:flex;justify-content:space-between;align-items:flex-end;height:640px;margin-top:20px;padding:0 10px">{bh}</div>
<div class="src">Sumber: data S-1 Anthropic via CNBC-TV18 / Yahoo Finance</div>
"""))

# 4 IPO
slides.append(frame(4, """
<div style="margin-top:130px"><span class="tag">NASDAQ : ANT</span></div>
<h1 style="font-size:96px;margin-top:30px">IPO terbesar<br><span class="neon">ke-2 sepanjang sejarah</span></h1>
<h1 class="cyan" style="font-size:170px;margin-top:30px">$61 Miliar</h1>
<p class="body" style="margin-top:6px">nilai penawaran saham awalnya.</p>
<div style="display:grid;gap:18px;margin-top:36px">
 <div class="card" style="display:flex;justify-content:space-between;align-items:center;opacity:.75"><span class="val" style="font-size:46px">#1 SpaceX</span><span class="lbl" style="margin:0">JUNI 2026</span></div>
 <div class="card" style="display:flex;justify-content:space-between;align-items:center;border-color:#3ad6ff;box-shadow:0 0 40px rgba(58,214,255,.35)"><span class="val cyan" style="font-size:46px">#2 Anthropic</span><span class="lbl" style="margin:0">NOV 2026</span></div>
</div>
<div class="src">Sumber: Renaissance Capital</div>
"""))

# 5 RUGI
slides.append(frame(5, """
<h1 style="font-size:130px;margin-top:150px">Tapi&hellip;<br><span class="neon">masih rugi besar</span></h1>
<h1 class="red" style="font-size:190px;margin-top:70px">-$80,7 M</h1>
<p class="body" style="margin-top:20px">rugi bersih di <b>6 bulan pertama 2026</b>.</p>
<div class="card" style="margin-top:60px"><p style="font-size:34px;line-height:1.45;color:#dbe7fb">Artinya: bangun AI itu <b style="color:#5fb0ff">mahal banget</b>. Server, chip, riset. Investor bayar buat <b style="color:#5fb0ff">masa depan</b>, bukan untung hari ini.</p></div>
<div class="src">Sumber: ABC News</div>
"""))

# 6 FAKTA UNIK
slides.append(frame(6, """
<div style="margin-top:130px"><span class="tag">FAKTA UNIK</span></div>
<h1 style="font-size:120px;margin-top:36px">1 lembar saham<br>= <span class="neon">50,1% suara</span></h1>
<p class="body" style="margin-top:36px">Founder Anthropic pegang <b>satu saham khusus (Class F)</b> yang isinya mayoritas hak suara. Jadi arah perusahaan tetap di tangan mereka.</p>
<div class="card" style="margin-top:60px;display:flex;gap:36px;align-items:center">
 <div class="val cyan" style="font-size:120px">5%</div>
 <p style="font-size:32px;line-height:1.4;color:#dbe7fb">saham ditaruh di <b>Public Benefit Fund</b>, dana khusus untuk kepentingan publik.</p>
</div>
<div class="src">Sumber: CNBC-TV18 / Yahoo Finance</div>
"""))

# 7 CTA
slides.append(frame(7, """
<h1 style="font-size:130px;margin-top:200px">AI udah bukan<br><span class="neon">tren lagi.</span></h1>
<p class="body" style="margin-top:40px;font-size:42px">Ini udah jadi <b>industri triliunan dolar.</b></p>
<div class="card" style="margin-top:70px;border-color:#3ad6ff;box-shadow:0 0 50px rgba(58,214,255,.3)">
 <p style="font-size:44px;line-height:1.35;font-weight:700">Kamu udah pakai AI buat kerja,<br>atau masih <span class="cyan">nonton doang?</span></p>
</div>
<h1 style="font-size:70px;margin-top:70px">&darr; Komen <span class="cyan">AI favoritmu</span></h1>
<p class="body" style="margin-top:20px;font-size:32px;color:#8fb2df">Follow buat update AI tiap minggu.</p>
""", swipe=False))

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width":1080,"height":1350})
        for i, html in enumerate(slides, 1):
            await pg.set_content(html)
            await pg.wait_for_timeout(200)
            await pg.screenshot(path=str(OUT / f"anthropic_ipo_{i:02d}.png"))
        await b.close()

asyncio.run(main())
print("ok")
