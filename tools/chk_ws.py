import sys
sys.stdout.reconfigure(encoding='utf-8')
from playwright.sync_api import sync_playwright
import pathlib
MG = pathlib.Path(__file__).resolve().parents[1]  # money-garden 根目錄
import os
def launch(p):
    # 有安裝 Google Chrome 就用它（中文字型較完整）；可用環境變數 CHROME_PATH 指定，否則用 Playwright 內建 Chromium
    exe = os.environ.get('CHROME_PATH') or next((x for x in [r"C:\Program Files\Google\Chrome\Application\chrome.exe",
          "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"] if os.path.exists(x)), None)
    return p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()

with sync_playwright() as p:
    b=launch(p)
    for f in ['elementary','jh']:
        pg=b.new_page(viewport={'width':800,'height':1000}); pg.goto((MG / f / 'worksheets.html').as_uri()); pg.emulate_media(media='print')
        r=pg.evaluate("[...document.querySelectorAll('.sheet')].map((s,i)=>[i+1,s.querySelector('h2').textContent.slice(0,10),s.clientHeight,s.scrollHeight])")
        for x in r:
            if x[3]>x[2]+1: print(f,'OVERFLOW',x)
        print(f,'checked',len(r))
    b.close()
