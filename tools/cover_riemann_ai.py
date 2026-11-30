# Cover 2026-11-30-riemann-ai (dari template_cover_person.py)
# TEMPLATE COVER "ORANG + MOCKUP" (ala ref @aiagently, tapi gaya Adam: gelap + highlight biru, Inter + Lora).
# Pakai: python3 tools/template_cover_person.py <output.jpg> [cutout.png]
#   cutout.png = foto Adam yang sudah dihapus background-nya (PNG transparan). Tanpa argumen = siluet placeholder.
import asyncio, sys, base64
from playwright.async_api import async_playwright

OUT = sys.argv[1]
CUT = sys.argv[2] if len(sys.argv) > 2 else None
BLUE = "#2563eb"; LIGHT = "#8fb8ff"

TITLE1, TITLE_HL, TITLE3 = "Misteri 167 Tahun", "Dipecahkan AI?", "(Hipotesis Riemann)"
DMS = [("Rina", "Kak, masih ready?", "2m"), ("Bayu", "Bisa COD ke Bekasi?", "5m"),
       ("Sari", "Minta pricelist dong kak", "8m"), ("Dimas", "Ongkir ke Bandung berapa?", "12m"),
       ("Putri", "Mau order 2 ya kak, transfer ke mana?", "18m")]

if CUT:
    img = base64.b64encode(open(CUT, "rb").read()).decode()
    person = f'<img src="data:image/png;base64,{img}" style="position:absolute;right:-190px;bottom:-150px;height:1060px;z-index:3;filter:drop-shadow(0 0 30px rgba(37,99,235,.45)) drop-shadow(0 30px 50px rgba(0,0,0,.6)) brightness(.95) contrast(1.05)">'
else:
    person = f"""<svg style="position:absolute;right:20px;bottom:0;z-index:3" width="560" height="860" viewBox="0 0 560 860">
<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a3550"/><stop offset="1" stop-color="#151b2a"/></linearGradient></defs>
<circle cx="290" cy="150" r="95" fill="url(#g)"/>
<path d="M120 860 C 110 520, 150 300, 290 290 C 430 300, 470 520, 460 860 Z" fill="url(#g)"/>
<text x="290" y="560" text-anchor="middle" font-family="DejaVu Sans Mono" font-size="26" letter-spacing="5" fill="{LIGHT}">[ FOTO KAMU ]</text></svg>"""

LINES = [("#8a8f9c","-- ilustrasi"),("#c792ea","theorem <span style='color:#fff'>riemann_hypothesis</span> :"),
 ("#e8eaf0","&nbsp;&nbsp;&forall; s, &zeta; s = 0 &rarr; &hellip;"),("#e8eaf0","&nbsp;&nbsp;&rarr; s.re = <span style='color:#8fb8ff'>1/2</span> := by"),
 ("#8a8f9c","&nbsp;&nbsp;-- 250.000+ halaman &hellip;"),("#5d6371","&nbsp;&nbsp;&#8942;")]
rows = "".join(f'<div style="font-family:DejaVu Sans Mono;font-size:21px;line-height:1.75;color:{c};white-space:nowrap">{t}</div>' for c,t in LINES)
rows += '<div style="margin-top:14px;padding-top:14px;border-top:1px solid rgba(255,255,255,.08);display:flex;align-items:center;gap:12px;font-weight:700;font-size:20px;color:#8fb8ff;white-space:nowrap"><span style="width:12px;height:12px;border-radius:50%;background:#8fb8ff;box-shadow:0 0 12px #8fb8ff"></span>Dicek mesin, belum dibaca manusia</div>'
HTML = f"""<html><head><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;background:#07080b;font-family:'Inter',sans-serif;color:#fff}}
.s{{position:relative;width:1080px;height:1350px;overflow:hidden;
 background:radial-gradient(1100px 520px at 50% -8%,rgba(37,99,235,.30),transparent 70%),radial-gradient(620px 620px at 76% 82%,rgba(37,99,235,.38),transparent 70%),#07080b}}
.hl{{display:inline-block;background:{BLUE};font-family:'Lora',serif;font-style:italic;font-weight:700;line-height:1.12;padding:4px 34px 14px 30px;letter-spacing:-1px}}
</style></head><body><div class="s">
<div style="position:absolute;top:58px;left:80px;right:80px;display:flex;justify-content:space-between;font-size:27px;font-weight:600;color:#d7dae2;z-index:6"><span>@adamalfarisihehe</span><span style="color:#8a8f9c;font-weight:500">01/07</span></div>

<div style="position:absolute;top:150px;left:0;right:0;text-align:center;z-index:5">
 <div style="font-weight:800;font-size:112px;letter-spacing:-5px;line-height:1;white-space:nowrap">{TITLE1}</div>
 <div class="hl" style="font-size:124px;margin-top:14px;white-space:nowrap">{TITLE_HL}</div>
 <div style="font-weight:800;font-size:56px;letter-spacing:-2px;text-align:left;padding-left:150px;margin-top:6px;color:#d7dae2">{TITLE3}</div>
</div>

<!-- panah coretan -->
<svg style="position:absolute;left:150px;top:520px;z-index:5" width="300" height="140" viewBox="0 0 300 140" fill="none" stroke="{LIGHT}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round">
 <path d="M280 40 C 230 10, 170 20, 175 55 C 180 90, 230 70, 215 45 C 200 20, 120 30, 40 105"/><path d="M40 105 L 48 72 M40 105 L 74 100"/></svg>

<!-- kartu DM -->
<div style="position:absolute;left:60px;top:660px;width:500px;padding:18px 26px;border-radius:30px;z-index:4;transform:rotate(-3deg);
 background:linear-gradient(160deg,rgba(22,28,44,.96),rgba(10,13,22,.96));border:1.5px solid rgba(143,184,255,.28);box-shadow:0 40px 80px rgba(0,0,0,.65),0 0 60px rgba(37,99,235,.25)">
 <div style="font-weight:800;font-size:20px;letter-spacing:4px;color:{LIGHT};padding:6px 0 8px">RiemannHypothesis.lean</div>
 {rows}
</div>
<!-- badge AI -->
<div style="position:absolute;left:470px;top:1090px;width:118px;height:118px;border-radius:30px;background:{BLUE};z-index:6;transform:rotate(10deg);display:flex;align-items:center;justify-content:center;
 font-family:'Lora',serif;font-style:italic;font-weight:700;font-size:58px;box-shadow:0 20px 40px rgba(0,0,0,.5),0 0 40px rgba(37,99,235,.6);border:3px solid rgba(255,255,255,.25)">AI</div>
<!-- sparkle -->
<svg style="position:absolute;left:575px;top:600px;z-index:2" width="100" height="100" viewBox="0 0 100 100"><path d="M50 0 C 54 38, 62 46, 100 50 C 62 54, 54 62, 50 100 C 46 62, 38 54, 0 50 C 38 46, 46 38, 50 0 Z" fill="{LIGHT}" opacity=".9"/></svg>
<svg style="position:absolute;left:930px;top:640px;z-index:2" width="50" height="50" viewBox="0 0 100 100"><path d="M50 0 C 54 38, 62 46, 100 50 C 62 54, 54 62, 50 100 C 46 62, 38 54, 0 50 C 38 46, 46 38, 50 0 Z" fill="#fff" opacity=".6"/></svg>

{person}
<div style="position:absolute;left:0;right:0;bottom:0;height:160px;background:linear-gradient(0deg,#07080b,rgba(7,8,11,0));z-index:4"></div>
<div style="position:absolute;bottom:110px;left:80px;font-size:19px;color:#5d6371;z-index:6">Sumber: IBM Think, OfficeChai (Nov 2026)</div>
<div style="position:absolute;bottom:60px;left:80px;font-weight:700;font-size:26px;letter-spacing:5px;color:#8a8f9c;z-index:6">GESER &rarr;</div>
</div></body></html>"""

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        await pg.set_content(HTML); await pg.wait_for_timeout(300)
        await pg.screenshot(path=OUT, type="jpeg", quality=90)
        await b.close()
asyncio.run(main()); print("ok")
