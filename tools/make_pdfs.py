import sys, pathlib, functools, threading, http.server
sys.stdout.reconfigure(encoding='utf-8')
from playwright.sync_api import sync_playwright
from pypdf import PdfReader, PdfWriter

MG = pathlib.Path(__file__).resolve().parents[1]  # money-garden 根目錄
import os
def launch(p):
    # 有安裝 Google Chrome 就用它（中文字型較完整）；可用環境變數 CHROME_PATH 指定，否則用 Playwright 內建 Chromium
    exe = os.environ.get('CHROME_PATH') or next((x for x in [r"C:\Program Files\Google\Chrome\Application\chrome.exe",
          "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"] if os.path.exists(x)), None)
    return p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()

http.server.SimpleHTTPRequestHandler.log_message = lambda *a: None
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 8771), functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(MG)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = 'http://127.0.0.1:8771/'
L1 = '原創設計：陳靜姿校長（https://chancey58-spec.github.io/）｜免費教育公益資源（CC BY-NC-SA 4.0 授權）'
L2 = '歡迎教育公益使用，禁止商業販售與去名轉載｜聯絡交流：chancey5818@gmail.com'
# 每頁底部署名：Chrome 列印時 position:fixed 的元素會出現在每一頁
FOOT_CSS = ('@media print{#cfoot{display:block!important;position:fixed;left:0;right:0;bottom:-11mm;text-align:center;'
            'font:7pt/1.5 "Microsoft JhengHei",sans-serif;color:#999}}#cfoot{display:none}body,body *{font-family:"Microsoft JhengHei","微軟正黑體",sans-serif!important}')
FOOT_JS = "(t)=>{const d=document.createElement('div');d.id='cfoot';d.innerHTML=t;document.body.appendChild(d)}"

def mark(path):
    r = PdfReader(str(path)); w = PdfWriter(clone_from=r)
    m = dict(r.metadata or {}); m['/ChanceyFooter'] = 'CHANCEY-PDF-FOOTER'; w.add_metadata(m)
    w.compress_identical_objects(remove_duplicates=True, remove_unreferenced=True)
    w.write(str(path))

JOBS = [('elementary/handbook.html', True), ('jh/handbook.html', True), ('parent/handbook.html', True),
        ('elementary/worksheets.html', False), ('jh/worksheets.html', False)]
only = sys.argv[1:]
with sync_playwright() as p:
    b = launch(p)
    for rel, footer in JOBS:
        if only and rel not in only: continue
        pg = b.new_page()
        pg.goto(BASE + rel, wait_until='networkidle')
        out = MG / rel.replace('.html', '.pdf')
        if footer:
            pg.add_style_tag(content=FOOT_CSS)
            ft='<div style="width:100%;text-align:center;font-size:7px;line-height:1.5;color:#999;font-family:Microsoft JhengHei,sans-serif">'+L1+'<br>'+L2+'</div>'
            pg.pdf(path=str(out), format='A4', print_background=True, display_header_footer=True, header_template='<div></div>', footer_template=ft, margin={'top': '15mm', 'bottom': '19mm', 'left': '15mm', 'right': '15mm'})
        else:
            pg.pdf(path=str(out), format='A4', print_background=True, prefer_css_page_size=True)
        mark(out)
        print(rel, '->', len(PdfReader(str(out)).pages), 'pages', out.stat().st_size // 1024, 'KB')
        pg.close()
    b.close()
srv.shutdown()
