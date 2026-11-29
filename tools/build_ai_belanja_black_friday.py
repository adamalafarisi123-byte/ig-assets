# TEMPLATE DEFAULT (gaya clean dark + highlight biru, ref @ruangsepri). Contoh lengkap: carousel openai-vs-apple.
# Pakai: python3 tools/template_build.py <folder-output> [foto-slide1.jpg]  (tanpa foto = placeholder FOTO MENYUSUL)
# Salin file ini, ganti isi list S (page()/content()), render, cek contact sheet.
import asyncio, pathlib, sys, base64
from playwright.async_api import async_playwright

OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
PHOTO = sys.argv[2] if len(sys.argv) > 2 else None
TOTAL = 7
BLUE = "#2563eb"; LIGHT = "#8fb8ff"

CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;background:#07080b;font-family:'Inter',sans-serif;color:#fff}}
.s{{position:relative;width:1080px;height:1350px;overflow:hidden;padding:0 80px;
 background:radial-gradient(1100px 520px at 50% -8%,rgba(37,99,235,.30),transparent 70%),radial-gradient(900px 500px at 50% 108%,rgba(37,99,235,.16),transparent 70%),#07080b}}
.top{{position:absolute;top:58px;left:80px;right:80px;display:flex;justify-content:space-between;font-size:27px;font-weight:600;color:#d7dae2;z-index:5}}
.top .n{{color:#8a8f9c;font-weight:500}}
.lbl{{font-weight:800;font-size:34px;letter-spacing:5px;color:{LIGHT};text-transform:uppercase}}
.h{{font-weight:800;font-size:112px;letter-spacing:-4px;line-height:1.02}}
.hl{{display:inline-block;background:{BLUE};font-family:'Lora',serif;font-style:italic;font-weight:700;font-size:118px;line-height:1.12;padding:4px 34px 14px 30px;margin:14px 0 14px -14px;letter-spacing:-1px}}
.sub{{font-weight:800;font-size:64px;letter-spacing:-2.5px;line-height:1.05}}
.body{{font-size:36px;line-height:1.4;color:#a3a8b5;margin-top:34px}}
.body b{{color:#fff;font-weight:600}}
.list{{margin-top:30px}}
.row{{display:flex;gap:26px;align-items:baseline;border-top:1.5px solid rgba(255,255,255,.12);padding:20px 0}}
.row:last-child{{border-bottom:1.5px solid rgba(255,255,255,.12)}}
.row .k{{font-weight:800;font-size:26px;color:{LIGHT};min-width:36px}}
.row .t{{font-size:35px;color:#e8eaf0;line-height:1.3}}
.row .t b{{color:{LIGHT};font-weight:700}}
.tl{{font-family:'Lora',serif;font-style:italic;font-weight:700;font-size:54px;color:{LIGHT};margin-top:34px}}
.src{{position:absolute;bottom:64px;left:80px;right:300px;font-size:20px;color:#5d6371;line-height:1.35}}
.geser{{position:absolute;bottom:60px;right:80px;font-weight:700;font-size:26px;letter-spacing:5px;color:#8a8f9c}}
"""

def page(n, inner, foot=None):
    foot = foot if foot is not None else '<div class="geser">GESER &rarr;</div>'
    return f"""<html><head><style>{CSS}</style></head><body><div class="s">
<div class="top"><span>@adamalfarisihehe</span><span class="n">{n:02d}/{TOTAL:02d}</span></div>
{inner}{foot}</div></body></html>"""

def content(n, lbl, h, hl, sub, body, rows, tl, src):
    r = "".join(f'<div class="row"><span class="k">{i:02d}</span><span class="t">{t}</span></div>' for i, t in enumerate(rows, 1))
    return page(n, f"""<div style="margin-top:170px">
<div class="lbl">{lbl}</div>
<div class="h" style="margin-top:34px">{h}</div>
<div class="hl">{hl}</div>
<div class="sub">{sub}</div>
<p class="body">{body}</p>
<div class="list">{r}</div>
<div class="tl">{tl}</div></div>
<div class="src">Sumber: {src}</div>""")

if PHOTO:
    IMG = base64.b64encode(open(PHOTO, "rb").read()).decode()
    photo = f'<div style="position:absolute;left:0;top:0;width:1080px;height:940px;background:url(data:image/jpeg;base64,{IMG}) center 25%/cover;filter:brightness(.72) saturate(.85) contrast(1.08)"></div>'
else:
    photo = """<div style="position:absolute;left:0;top:0;width:1080px;height:940px;background:radial-gradient(520px 420px at 50% 45%,rgba(37,99,235,.38),transparent 72%),linear-gradient(170deg,#0b1a3d,#070b18 65%,#07080b)">
<div style="position:absolute;inset:0;background-image:linear-gradient(rgba(143,184,255,.10) 1px,transparent 1px),linear-gradient(90deg,rgba(143,184,255,.10) 1px,transparent 1px);background-size:60px 60px"></div>
<div style="position:absolute;left:0;right:0;top:380px;text-align:center;font-family:'DejaVu Sans Mono';font-size:30px;letter-spacing:6px;color:#8fb8ff">[ FOTO MENYUSUL ]</div></div>"""

S = []
S.append(page(1, photo + """
<div style="position:absolute;left:0;top:0;width:1080px;height:960px;background:linear-gradient(180deg,rgba(7,8,11,.9) 0%,rgba(7,8,11,.25) 14%,rgba(7,8,11,0) 30%,rgba(7,8,11,0) 48%,rgba(7,8,11,.8) 78%,#07080b 98%),linear-gradient(0deg,rgba(37,99,235,.12),rgba(37,99,235,.12))"></div>
<div style="position:absolute;left:70px;right:70px;top:800px;text-align:center">
 <div class="h" style="font-size:112px">Pembeli dari</div>
 <div class="hl" style="font-size:132px;margin:10px 0 8px">Chatbot AI</div>
 <div class="sub" style="text-align:right;font-size:58px;padding-right:20px">68% lebih rajin checkout</div>
</div>
<div style="position:absolute;left:0;right:0;bottom:60px;text-align:center;font-weight:700;font-size:26px;letter-spacing:5px;color:#8a8f9c">GESER &rarr;</div>
<div style="position:absolute;left:0;right:0;bottom:112px;text-align:center;font-size:19px;color:#5d6371">Sumber: Adobe Analytics via CMSWire (28 Nov 2026)</div>
""", foot=""))

S.append(content(2, "Black Friday 2026", "Belanja Online", "Pecah Rekor", "US$13,1 miliar sehari",
  "Belanja online di AS naik <b>11,1%</b>, lewat dari prediksi Adobe.",
  ["Data <b>Adobe Analytics</b> dari transaksi situs ritel AS", "Traffic AI = <b>klik dari chatbot/browser AI</b> ke toko", "Traffic dari AI naik <b>100%</b> dibanding 2025"],
  "Yang paling menarik: dari AI.", "Adobe via CMSWire, Forbes (28 Nov 2026)"))

S.append(content(3, "Angkanya", "Yang Datang", "dari AI", "lebih niat belanja",
  "Dibanding pengunjung dari email, iklan &amp; sosmed:",
  ["Konversi <b>68% lebih tinggi</b>", "Pendapatan per kunjungan <b>+126%</b>", "Waktu di situs <b>+84%</b>", "<b>61%</b> lebih mungkin add to cart"],
  "Bukan mampir, tapi beli.", "Adobe via CMSWire (28 Nov 2026)"))

S.append(content(4, "Kenapa?", "Mereka Udah", "Riset Duluan", "sebelum masuk toko",
  "Tanya chatbot dulu, bandingin, baru klik toko yang direkomendasiin.",
  ["Kabur langsung <b>51% lebih jarang</b>", "Halaman yang dilihat <b>+43%</b>", "~<b>1/3 lebih jarang</b> retur barang (survei Adobe)", "AI bikin orang <b>langsung pilih toko</b> tertentu"],
  "Keputusan udah jadi duluan.", "Adobe via CMSWire; Sensormatic via Forbes"))

S.append(content(5, "Pemain besar", "Amazon &amp;", "Walmart", "pasang asisten AI sendiri",
  "Klaim mereka sendiri, jadi tetap kritis ya:",
  ["Amazon: user asisten AI <b>~60%</b> lebih sering beli", "Walmart: user Sparky, nilai order <b>+35%</b>", "NRF: <b>59%</b> pembeli rencana pakai AI", "Salesforce: <b>US$75,8 M</b> belanja dipengaruhi AI"],
  "Belanja via AI udah normal.", "CMSWire (28 Nov 2026)"))

S.append(content(6, "Buat UMKM", "Toko Kamu", "Kebaca AI?", "ini PR-nya",
  "Adobe: rata-rata homepage ritel AS cuma <b>63%</b> isinya kebaca AI.",
  ["Tulis <b>detail produk</b> lengkap &amp; jelas", "Bikin <b>FAQ</b> + info retur/garansi", "Tambah <b>panduan beli</b> &amp; perbandingan", "Kurangi halaman yang isinya <b>cuma banner</b>"],
  "Nggak kebaca = nggak disaranin.", "Adobe (29 Okt 2026)"))

S.append(page(7, """
<div style="position:absolute;left:60px;right:60px;top:320px;text-align:center">
 <div class="h" style="font-size:100px">Sekarang Orang</div>
 <div class="hl" style="font-size:120px;margin:10px 0 0">Tanya AI Dulu.</div>
 <p class="body" style="margin-top:60px;font-size:38px">Kamu pernah beli barang gara-gara<br>rekomendasi ChatGPT/AI?</p>
 <div style="font-weight:700;font-size:44px;color:#c9ccd4;margin-top:70px">Komen</div>
 <div style="font-weight:900;font-size:94px;letter-spacing:-3px;color:#8fb8ff;margin-top:10px;line-height:1;white-space:nowrap">&ldquo;PERNAH&rdquo; / &ldquo;BELUM&rdquo;</div>
 <p class="body" style="margin-top:34px;font-size:36px">+ barangnya apa, ceritain di komen</p>
</div>""", foot="""
<div style="position:absolute;bottom:62px;left:80px;font-size:27px;color:#7c8190;font-weight:500">Simpan buat nanti &#9733;</div>
<div style="position:absolute;bottom:62px;right:80px;font-size:27px;color:#7c8190;font-weight:500">Follow @adamalfarisihehe</div>"""))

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
