import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=b.new_page(viewport={'width':1000,'height':800},device_scale_factor=2)
    pg.goto('file://'+sys.argv[1]); pg.locator('.w').screenshot(path=sys.argv[2]); b.close()
