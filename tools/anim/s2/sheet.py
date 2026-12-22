from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':1080,'height':1350});g.on('pageerror',lambda e:print(e))
    g.goto('file://'+os.path.dirname(os.path.abspath(__file__))+'/sheet.html');g.wait_for_function('window.READY');g.locator('canvas').screenshot(path='/home/claude/cast-arjun-maya-leo.png');b.close()
