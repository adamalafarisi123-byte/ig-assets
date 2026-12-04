import re, os
D = '2026-12-04-google-live-translate'; os.makedirs(D, exist_ok=True)
T = {i: open(f'tools/style-v3/0{i}.html').read() for i in range(1, 9)}
HS = re.search(r'<span style="(background: #2F6BFF; color: #FFFFFF; font-family[^"]*)"', T[2]).group(1)
def hl(s): return f'<span style="{HS}">{s}</span>'
def head(i): return T[i].split('<div style="width: 1080px; height: 1350px')[0]
TAIL = '\n</div>\n</x-dc>\n\n</body>\n</html>\n'
def page(n, body, left='', gap=44, last=False):
    nxt = '' if last else '<span style="font-size: 28px; font-weight: 600">Geser <span style="color: #2F6BFF">→</span></span>'
    return head(2) + f'''<div style="width: 1080px; height: 1350px; box-sizing: border-box; padding: 88px 96px; background: #0A0B10; color: #F4F5F8; font-family: Inter, sans-serif; display: flex; flex-direction: column; overflow: hidden">
<div style="display: flex; justify-content: space-between; align-items: center; font-size: 26px; font-weight: 500; color: #8A90A0"><span>{n:02d} / 08</span><span>@adamalfarisihehe</span></div>
<div style="flex-grow: 1; display: flex; flex-direction: column; justify-content: center; gap: {gap}px">
{body}
</div>
<div style="display: flex; justify-content: space-between; align-items: center; gap: 24px; font-size: 24px; font-weight: 500"><span style="color: #8A90A0">{left}</span>{nxt}</div>''' + TAIL
def h2(s, px=88): return f'<h2 style="margin: 0; font-size: {px}px; line-height: 1.18; font-weight: 900; letter-spacing: -0.035em">{s}</h2>'
def p(s, px=36, c='#D5D8E0'): return f'<p style="margin: 0; font-size: {px}px; line-height: 1.45; color: {c}">{s}</p>'
def rows(items, lw=190):
    return '<div style="display: flex; flex-direction: column; gap: 20px">' + ''.join(
        f'<div style="display: flex; gap: 28px; align-items: flex-start; background: #12141B; border: 1px solid #23262F; border-radius: 20px; padding: 30px 34px"><span style="font-size: 30px; font-weight: 800; color: #2F6BFF; width: {lw}px; flex-shrink: 0; line-height: 1.4">{a}</span><span style="font-size: 32px; line-height: 1.4; color: #D5D8E0">{b}</span></div>' for a, b in items) + '</div>'
def nums(items):
    return '<div style="display: flex; flex-direction: column; gap: 20px">' + ''.join(
        f'<div style="display: flex; gap: 28px; align-items: flex-start; background: #12141B; border: 1px solid #23262F; border-radius: 20px; padding: 32px 34px"><span style="font-size: 44px; font-weight: 900; color: #2F6BFF; line-height: 1.1">{i:02d}</span><div style="display: flex; flex-direction: column; gap: 8px"><span style="font-size: 34px; font-weight: 800; line-height: 1.25">{a}</span><span style="font-size: 28px; line-height: 1.4; color: #A9AEBB">{b}</span></div></div>' for i, (a, b) in enumerate(items, 1)) + '</div>'

# slide 1: pakai foto kalau photo.jpg ada, kalau tidak placeholder
s = T[1]
img = re.search(r'<img [^>]*>', s).group(0)
if os.path.exists(f'{D}/photo.jpg'):
    s = s.replace(img, re.sub(r'alt="[^"]*"', 'alt="foto cover"', img))
else:
    s = s.replace(img, '<div style="width: 1080px; height: 520px; background: #23262F; display: flex; align-items: center; justify-content: center; font-size: 44px; font-weight: 800; letter-spacing: 0.12em; color: #8A90A0">FOTO MENYUSUL</div>')
s = s.replace('CERITA INVESTASI · $NVDA', 'UPDATE GOOGLE TRANSLATE')
s = re.sub(r'(<h1 [^>]*>).*?</h1>', lambda m: m.group(1) + 'Orang ngomong asing, kamu dengar ' + hl('bahasa Indonesia') + '</h1>', s, flags=re.S)
s = re.sub(r'(<p [^>]*>).*?</p>', lambda m: m.group(1) + 'Live Translate Google di-upgrade. Bisa pakai headset apa aja.</p>', s, count=1, flags=re.S)
s = s.replace('Kisah penyesalan termahal di era AI', 'Cek fiturnya di HP-mu')
S = {1: s}

S[2] = page(2, h2('Apa yang ' + hl('baru?')) + rows([
 ('2 DES', 'Google rilis model suara baru: <b>Gemini 4 Live Translate</b>.'),
 ('DI MANA', 'App Google Translate, Android &amp; iOS. Digulirkan global mulai hari itu.'),
 ('BAHASA', '70+ bahasa. Live Translate juga mendukung <b>Bahasa Indonesia</b>.'),
 ('ALAT', 'Headset atau earphone apa aja. Nggak harus merek tertentu.')]),
 'Sumber: Google Blog, Google Translate Help')

S[3] = page(3, h2('Jedanya dipangkas ' + hl('hampir setengah')) +
 '''<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 24px">
<div style="background: #12141B; border: 1px solid #23262F; border-radius: 24px; padding: 40px 36px; display: flex; flex-direction: column; gap: 14px"><span style="font-size: 26px; font-weight: 600; color: #8A90A0; letter-spacing: 0.06em">SEBELUMNYA</span><span style="font-size: 82px; font-weight: 900; letter-spacing: -0.03em">&gt;3 dtk</span></div>
<div style="background: #12141B; border: 2px solid #2F6BFF; border-radius: 24px; padding: 40px 36px; display: flex; flex-direction: column; gap: 14px"><span style="font-size: 26px; font-weight: 600; color: #8A90A0; letter-spacing: 0.06em">SEKARANG</span><span style="font-size: 82px; font-weight: 900; letter-spacing: -0.03em; color: #2F6BFF">&lt;2 dtk</span></div></div>''' +
 p('Itu waktu tunggu sampai terjemahan mulai terdengar.') +
 p('Kecil di angka, tapi kerasa banget pas lagi ngobrol: nggak terlalu lama diam-diaman.', 36, '#A9AEBB'),
 'Angka dari pengujian Google sendiri')

S[4] = page(4, h2('Ada ' + hl('3 mode')) + rows([
 ('Listening', 'Dengerin terjemahan lewat headset, atau HP ditempel ke telinga. Cocok buat webinar atau tour guide.'),
 ('Conversation', 'Ngobrol gantian, terjemahan keluar dari speaker HP atau headset.'),
 ('Text only', 'Baca terjemahannya aja, tanpa suara. Cocok di tempat yang harus hening.')], 230) +
 p('Mikrofonnya otomatis mendeteksi kapan bahasanya ganti.', 34, '#A9AEBB'),
 'Sumber: Google Translate Help')

S[5] = page(5, h2('Cara cobanya, ' + hl('4 langkah')) + rows([
 ('1', 'Update app <b>Google Translate</b> ke versi terbaru.'),
 ('2', 'Sambungkan headset atau earphone.'),
 ('3', 'Buka app, tap <b>Live translate</b> di bagian bawah.'),
 ('4', 'Pilih mode dan bahasanya. Mulai dengerin.')], 40) +
 p('Menunya belum muncul? Bisa jadi belum sampai ke HP-mu.', 34, '#A9AEBB'),
 'Sumber: Google Translate Help')

S[6] = page(6, h2('Tapi ' + hl('baca dulu') + ' ini') + rows([
 ('OFFLINE', 'Unduh bahasa buat Live Translate tanpa internet baru ada di <b>Pixel 9, 10, dan 11</b>.'),
 ('MEET', 'Terjemahan suara di Google Meet buat pelanggan Google AI yang memenuhi syarat.'),
 ('AKURASI', 'Klaim cepatnya dari Google. Hasil di logat atau tempat berisik, tes sendiri dulu.')]) +
 '<div style="background: #12141B; border: 2px solid #2F6BFF; border-radius: 24px; padding: 34px 38px; font-size: 32px; line-height: 1.45; color: #D5D8E0">Bonus: audio hasil terjemahannya diberi watermark <b>SynthID</b>, biar ketahuan itu suara buatan AI.</div>',
 'Sumber: Google Blog, Google Translate Help', 40)

S[7] = page(7, h2('3 pelajaran biar ' + hl('kepakai.'), 80) + nums([
 ('Mulai dari mode dengerin.', 'Coba di video atau webinar berbahasa asing.'),
 ('Tes sebelum momen penting.', 'Jangan baru pertama buka pas ketemu klien atau turis.'),
 ('Urusan serius tetap cek ulang.', 'Kontrak, uang, dan kesehatan jangan cuma andalkan AI.')]))

S[8] = page(8, h2('Mau dipakai buat ' + hl('ngobrol sama siapa?'), 96) +
 p('Bule yang nanya jalan, supplier luar, atau idol favorit? Tulis di komen.', 38) +
 '<div style="background: #2F6BFF; border-radius: 28px; padding: 44px; display: flex; flex-direction: column; gap: 12px"><span style="font-size: 30px; font-weight: 600; color: #DCE6FF">Mau update AI, tech &amp; finance tiap hari?</span><span style="font-size: 58px; font-weight: 900; letter-spacing: -0.02em; color: #FFFFFF">Follow @adamalfarisihehe</span></div>' +
 '<span style="font-size: 30px; font-weight: 600; color: #A9AEBB">Simpan post ini &amp; kirim ke temen yang mau traveling.</span>',
 'Sumber: Google Blog, Google Translate Help, 9to5Mac', 48, last=True)

for i, h in S.items(): open(f'{D}/{i:02d}.html', 'w').write(h)
