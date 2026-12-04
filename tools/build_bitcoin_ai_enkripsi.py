import sys
D='2026-12-04-bitcoin-ai-enkripsi'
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
def cover(photo=sys.argv[1] if len(sys.argv)>1 else None):
    if photo: img=f'<img src="{photo}" style="width:1080px;height:520px;object-fit:cover;object-position:center 20%;display:block">'
    else: img='<div style="width:1080px;height:520px;background:#1A1D26;display:flex;align-items:center;justify-content:center;font-size:48px;font-weight:800;letter-spacing:.12em;color:#5C6372">FOTO MENYUSUL</div>'
    tag='<span style="background:rgba(10,11,16,.6);padding:8px 16px;border-radius:8px">'
    return f'{HEAD}<div style="{BASE}"><div style="position:relative;width:1080px;height:640px;flex-shrink:0">{img}<div style="position:absolute;left:0;right:0;top:240px;height:281px;background:linear-gradient(to bottom,rgba(10,11,16,0),#0A0B10)"></div><div style="position:absolute;top:64px;left:80px;right:80px;display:flex;justify-content:space-between;font-size:30px;font-weight:600">{tag}01 / 08</span>{tag}@adamalfarisihehe</span></div></div><div style="flex-grow:1;margin-top:-90px;position:relative;padding:0 80px 64px;display:flex;flex-direction:column;gap:26px"><div style="align-self:flex-start;font-size:30px;font-weight:700;letter-spacing:.12em;background:#0A0B10;border:2px solid #2F6BFF;border-radius:999px;padding:10px 24px">KRIPTO &amp; AI · $BTC</div><h1 style="margin:0;font-size:94px;line-height:1.22;font-weight:900;letter-spacing:-0.035em">Bitcoin ambrol 12% {hl("gara-gara AI?")}</h1>{p("Sempat tembus ke bawah US$51 ribu, terendah dalam 2 tahun.",40)}<div style="flex-grow:1"></div><div style="display:flex;justify-content:space-between;font-size:34px;font-weight:600"><span style="color:#8A90A0">Baca dulu sebelum panik</span><span>Geser <span style="color:#2F6BFF">→</span></span></div></div></div></body></html>'
S=[cover()]
S.append(page(2, h2("Kamis merah buat "+hl("pemegang kripto."))
 + card(label("BITCOIN DALAM 24 JAM · 3 DES")+big("−12%",130,"#2F6BFF")+p("Sempat turun lebih dari 14% dan tembus ke bawah US$51.000.",32),True)
 + card(label("POSISI LONG DILIKUIDASI")+big("&gt;US$1 miliar",76)+p("Hanya dalam 4 jam. Ini taruhan “harga naik” pakai utang.",32))
 + p("Ether dan Solana ikut turun."), "Waktu AS · CNN, Euronews (data CoinGlass)"))
S.append(page(3, h2("Pemicunya? Peringatan "+hl("badan intelijen AS."))
 + p("2 Desember, NSA bilang temuan dari AI canggih berdampak pada <b>sebagian</b> sistem kriptografi.",40)
 + card(label("KRIPTOGRAFI ITU APA?","#2F6BFF")+p("Gembok digital. Dipakai buat ngamanin chat, bank, sampai dompet kripto.",34),True)
 + card(label("YANG BELUM JELAS")+p("NSA <b>gak menyebut</b> temuan apa persisnya dan sistem mana yang kena.",34)), "Sumber: Euronews, Forbes"))
S.append(page(4, h2("Kenapa Bitcoin "+hl("ikut kena?"))
 + p("Transaksi Bitcoin “ditandatangani” pakai kriptografi bernama <b>elliptic curve</b> (ECDSA).",40)
 + card(label("CEO CLOUDFLARE, MATTHEW PRINCE","#2F6BFF")+p("Menurutnya, anggap saja semua yang pakai RSA atau elliptic curve sudah terdampak.",36),True)
 + '<p style="margin:0;font-family:Lora,serif;font-style:italic;font-size:54px;line-height:1.2">“This is no longer a drill.”</p><span style="font-size:26px;color:#8A90A0;margin-top:-24px">Matthew Prince · artinya: ini bukan latihan lagi</span>', "Sumber: Euronews, Forbes"))
S.append(page(5, h2("Plot twist: Bitcoin "+hl("belum dibobol."))
 + card(label("SERANGAN KE BITCOIN YANG DIPUBLIKASIKAN")+big("0",170,"#2F6BFF"),True)
 + p("NSA bersama 2 lembaga AS lain juga bilang temuan ini <b>bukan ancaman langsung dan meluas</b>.",38)
 + col('<p style="margin:0;font-family:Lora,serif;font-style:italic;font-size:50px;line-height:1.25">“Nothing wrong with Bitcoin today. It’s safe.”</p><span style="font-size:26px;color:#8A90A0">Matt Hougan, Bitwise · hari ini Bitcoin masih aman</span>',14), "Sumber: Euronews, CNN"))
S.append(page(6, h2("Terus, solusinya "+hl("apa?"))
 + p("Pindah ke kriptografi “tahan komputer kuantum”. Amazon, Apple, Google, Microsoft, OpenAI, Anthropic, dkk. ikut mendukung migrasi ini.",36)
 + card(label("BUAT BITCOIN, GAK SESIMPEL UPDATE APLIKASI","#2F6BFF")+p("Gak ada bos pusat. Jaringannya harus sepakat dulu, lalu pengguna pindah ke alamat baru.",36),True)
 + card(label("ELON MUSK")+p("Bilang upgrade kriptografi itu sangat penting, sambil bercanda Bitcoin aman “untuk sekarang”.",34)), "Sumber: Euronews, Forbes"))
def les(n,t,d): return f'<div style="display:flex;gap:28px;background:#12141B;border:1px solid #23262F;border-radius:20px;padding:32px 34px"><span style="font-size:44px;font-weight:900;color:#2F6BFF;line-height:1.1">{n}</span><div style="display:flex;flex-direction:column;gap:8px"><span style="font-size:34px;font-weight:800;line-height:1.25">{t}</span><span style="font-size:28px;line-height:1.4;color:#A9AEBB">{d}</span></div></div>'
S.append(page(7, h2("3 pelajaran buat "+hl("investor ritel."),80)
 + col(les("01","Baca lebih dari judul.","“Berisiko di masa depan” beda sama “sudah dibobol”.")+les("02","Hati-hati main leverage.","Satu berita bisa nyapu posisi utang dalam hitungan jam.")+les("03","Waspada “upgrade wallet” palsu.","Jangan kasih seed phrase ke siapa pun, apa pun alasannya."),20), "Bukan saran beli/jual. DYOR."))
S.append(page(8, h2("Kamu tim "+hl("hold atau cabut?"),96)
 + p("Komen HOLD, CABUT, atau NONTON AJA, plus alasanmu.",38)
 + '<div style="background:#2F6BFF;border-radius:28px;padding:44px;display:flex;flex-direction:column;gap:12px"><span style="font-size:30px;font-weight:600;color:#DCE6FF">Mau update AI, tech &amp; finance tiap hari?</span><span style="font-size:58px;font-weight:900;letter-spacing:-0.02em">Follow @adamalfarisihehe</span></div>'
 + p("Simpan post ini &amp; kirim ke temen yang pegang kripto.",30,"#A9AEBB"),
 "Sumber: CNN, Euronews, Forbes (3 Des 2026)", False))
for i,h in enumerate(S,1): open(f'{D}/{i:02d}.html','w').write(h)
