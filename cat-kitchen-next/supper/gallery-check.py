"""Verify the standalone drawing demo offline without relaxing its CSP."""
from pathlib import Path
from time import monotonic
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=str(Path("R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell").resolve()),args=['--no-sandbox','--disable-cache'])
    for w,h in [(320,568),(390,844)]:
        page=browser.new_page(viewport={'width':w,'height':h},device_scale_factor=2,is_mobile=True,has_touch=True,reduced_motion='reduce')
        errors=[];network=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.on('request',lambda q:network.append(q.url) if q.url.startswith(('http:','https:')) else None)
        page.goto((Path(__file__).resolve().with_name('index.html')).as_uri())
        page.set_default_timeout(5000)
        for mode in range(5):
            page.locator(f'[data-n="{mode}"]').tap()
            assert page.evaluate('view')==mode
            if mode in [1,2,3]:
                bounds=page.locator('canvas').bounding_box()
                for j in (1,2,3,0):
                    page.touchscreen.tap(bounds['x']+bounds['width']*.5,bounds['y']+bounds['height']*.89)
                    assert page.evaluate('room')==j
            before=page.evaluate('t')
            page.locator('#step').tap()
            assert page.evaluate('!running') and page.evaluate('t')>before
            for height in [780,640]:
                page.locator('#size').tap()
                assert page.evaluate('canvas.height')==height*2
                assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
        page.locator('#play').tap()
        deadline=monotonic()+3
        while not page.evaluate('running && t>600'):
            assert monotonic()<deadline,errors
        assert not errors and not network,(errors,network)
        print('offline',w,'5 tabs, 12 rooms, playback, step, height OK, no network')
        page.close()
    browser.close()
