"""Independent browser paths. The file under test is opened from disk with the network disabled.
Control only the test clock. No inventory, game state or outcomes are injected.
Run python3 -B check.py [index.html path] [path to Chromium] with Playwright installed.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
import sys
src=Path(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name('index.html')).resolve().as_uri()
exe=Path(sys.argv[2] if len(sys.argv)>2 else 'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell').resolve()
CLOCK="""let vt=0,queue=[];window.requestAnimationFrame=(f)=>queue.push(f);
Object.defineProperty(performance,'now',{value:()=>vt});
window.turn=ms=>{while(ms>0){const q=Math.min(100,ms);ms-=q;vt+=q;const list=queue;queue=[];for(const cb of list)cb(vt)}};"""
LAYOUT="""()=>[...document.querySelectorAll('button')].map(e=>{const {x,y,width:w,height:h}=e.getBoundingClientRect();return [e.dataset.id,x,y,w,h]})"""
STATE="""()=>{const entries=[0,1].map(i=>JSON.parse(localStorage.getItem('lantern.portable.v2'+i))).filter(Boolean).sort((a,b)=>b.n-a.n);return JSON.parse(entries[0]?.body||'{}')}"""
def check(browser,w,h):
    context=browser.new_context(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True,is_mobile=True,offline=True)
    p=context.new_page();errors=[];network=[];hits=0;views=0;minimum=500
    p.on('request',lambda q:network.append(q.url) if q.url.startswith(('http://','https://')) else None)
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.add_init_script(CLOCK)
    p.goto(src,wait_until='load')
    def stats():return p.evaluate(STATE)
    def turn(ms):
        p.evaluate('n=>turn(n)',ms)
        assert not errors,errors[:2]
    def layout():
        nonlocal views,minimum
        buttons=p.evaluate(LAYOUT);views+=1
        assert not errors,errors
        for i,(name,x,y,a,b) in enumerate(buttons):
            assert x>=-.1 and y>=-.1 and x+a<=w+.1 and y+b<=h+.1,(name,x,y,a,b)
            minimum=min(minimum,a,b)
            for key,x1,y1,a1,b1 in buttons[:i]:
                assert min(x+a,x1+a1)-max(x,x1)<.1 or min(y+b,y1+b1)-max(y,y1)<.1,(name,key,buttons)
        return {key:(x+a/2,y+b/2) for key,x,y,a,b in buttons}
    def tap(*items):
        nonlocal hits
        for item in items:
            boxes=layout()
            assert item in boxes,(w,item,list(boxes),errors)
            p.touchscreen.tap(*boxes[item]);hits+=1
            assert not errors,errors
    def reload():
        p.reload(wait_until='load');turn(35)
    turn(20)
    tap('sound','sound','link2','family3','item52','more','less','close','next','prev','back')
    tap('link3','next','pick12','back')
    assert stats()['look']==12
    tap('link0','ch0','tier0','choose','room0','tile6','offer0')
    before=stats()['run']['food']
    tap('commit')
    assert stats()['run']['food']==before-27
    tap('tile6','cancel','cancel','close')
    tap('tile7','offer0','commit','tile2','family2','offer36','commit')
    assert stats()['run']['food']==before-54
    tap('close','pause','help','ok','leave')
    hold=stats()['run']['t'];reload();assert stats()['run']['t']==hold
    tap('start','atlas','focus2','own','pause')
    turn(4000);assert stats()['run']['t']==hold
    tap('resume');turn(14000)
    tap('tile2','family2','offer36','commit');turn(18000)
    tap('tile1','next','next','offer8','commit');turn(30500)
    b=stats();print(w,'chapter',b['result'],flush=True)
    assert b['result']['ok'] and b['marks']==1 and b['unlocked']==1
    reload();assert stats()['marks']==1 and 'again' in layout()
    tap('again','back','back','start','mode1','choose','room1');turn(78000)
    assert stats()['result'] and not stats()['result']['ok']
    tap('done','link1','next','next','pick18','visit','mode0','mate1','choose','room2')
    tap('special');turn(120);tap('pause','leave');before=stats()['run']['squad'][2]['door'];reload()
    tap('start');turn(220);tap('pause')
    after=stats()['run']['squad'][2]['door'];assert after<before,(after,before)
    reload();tap('start');turn(870);tap('pause');assert stats()['run']['squad'][2]['door']==after
    tap('resume')
    for _ in range(22):
        if not layout():turn(850)
        if 'done' in layout():break
        tap('paw');turn(1420)
    assert stats()['result']['ok'] and stats()['snacks']==3
    tap('done','link1','pick0','visit','mode1','mate0','choose','room0')
    for i in range(19):
        if not layout():turn(850)
        if 'done' in layout():break
        tap('special' if i==0 else 'paw');turn(1060)
    assert stats()['snacks']==6
    tap('done','daily','claim','claim','back','start','choose','room2','atlas','focus3','move')
    assert stats()['bonus']==0 and stats()['run']['home']==3
    turn(2600)
    tap('pause','leave')
    assert not network and not errors,(network,errors[:2])
    print(w,'OK',hits,'taps',views,'layout checks, min CSS',round(minimum,2),'rounds',stats()['rounds'],'wins',stats()['wins'],'snacks',stats()['snacks'],flush=True)
    context.close()
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path=str(exe),args=['--no-sandbox','--disable-cache'])
    for vp in [(320,568),(390,844)]:check(br,*vp)
    br.close()
