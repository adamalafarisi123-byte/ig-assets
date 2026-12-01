"""Render NN.html (1080x1350) di sebuah folder jadi NN.jpg.
Pakai: python3 tools/render_html.py <folder>
"""
import sys, glob, os, asyncio
from playwright.async_api import async_playwright
d = os.path.abspath(sys.argv[1])
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
        for f in sorted(glob.glob(f'{d}/[0-9][0-9].html')):
            await pg.goto('file://' + f); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f[:-5] + '.jpg', type='jpeg', quality=90,
                                clip={'x': 0, 'y': 0, 'width': 1080, 'height': 1350})
            print('ok', f[:-5] + '.jpg')
        await b.close()
asyncio.run(main())
