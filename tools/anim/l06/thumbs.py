import base64
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1920,'height':1080});pg.goto('file:///home/claude/anim/l06/thumbs.html');pg.wait_for_timeout(500)
    for v in 'AB':
        d=pg.evaluate(f"thumb('{v}')");open(f'thumb_{v}.jpg','wb').write(base64.b64decode(d.split(',')[1]))
    b.close()
