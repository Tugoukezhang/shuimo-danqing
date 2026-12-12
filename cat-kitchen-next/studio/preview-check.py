from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=str(Path("R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell").resolve()),args=['--no-sandbox','--disable-cache'])
 for w,h in [(320,568),(390,844)]:
  page=browser.new_page(viewport={'width':w,'height':h},device_scale_factor=2,is_mobile=True,has_touch=True,reduced_motion='reduce')
  errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.goto((Path(__file__).resolve().with_name('index.html')).as_uri())
  page.set_default_timeout(4000)
  for mode in range(4):
   page.locator(f'[data-n="{mode}"]').tap()
   assert page.evaluate('view')==mode
   before=page.evaluate('t');page.locator('#step').tap()
   assert page.evaluate('!running') and page.evaluate('t')>before
   for height in [780,640]:
    page.locator('#size').tap()
    assert page.evaluate('canvas.height')==height*2
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
  page.locator('#play').tap();page.wait_for_function('running && t>600')
  assert not errors,errors
  print('offline',w,'all modes, playback, step, height OK')
  page.close()
 browser.close()
