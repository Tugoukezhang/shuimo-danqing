"""Real R50 baseline vs independent guide bridge. Numeric UI/Rules observations
only. No screen captures, image output or game builds written. New log is text.
"""
from pathlib import Path
import argparse,hashlib,importlib.util,json,traceback
from playwright.sync_api import sync_playwright
qa=Path(__file__).resolve().parent;root=qa.parents[1];base=root/'R50-restored-clean'
p=argparse.ArgumentParser();p.add_argument('--log',required=True,type=Path);p.add_argument('--variant',choices=['baseline','candidate','both'],default='both');p.add_argument('--width',type=int,choices=[320,390]);p.add_argument('--case',choices=['repair','skip','both'],default='both');a=p.parse_args()
spec=importlib.util.spec_from_file_location('r50_bridge',qa/'r50-tutorial-bridge.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
src=(base/'wechat/screen.js').read_text()
chrome=root/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
URL='http://kitchen-guide.invalid/play.html'
HOOK=r"""
(()=>{const C=CanvasRenderingContext2D.prototype,fr=C.fillRect,ft=C.fillText;let labels=[];
window.guideFrameLabels=labels;window.guideTouches=[];
C.fillRect=function(x,y,w,h){if(this.canvas===document.querySelector('canvas')&&x===0&&y===0&&w===this.canvas.width&&h===this.canvas.height){labels=[];window.guideFrameLabels=labels;}return fr.call(this,x,y,w,h)};
C.fillText=function(t,x,y,...a){if(this.canvas===document.querySelector('canvas')){const tr=this.getTransform(),k=360/this.canvas.width,measure=this.measureText(t).width,ww=Math.min(measure,a.length?a[0]:Infinity),cx=x+(this.textAlign==='center'?0:['right','end'].includes(this.textAlign)?-ww/2:ww/2);labels.push({t:String(t),x:(tr.a*cx+tr.c*y+tr.e)*k,y:(tr.b*cx+tr.d*y+tr.f)*k,w:Math.abs(tr.a)*ww*k,font:this.font,compression:measure>ww+1});}return ft.call(this,t,x,y,...a)};
document.addEventListener('pointerup',e=>guideTouches.push({trusted:e.isTrusted,type:e.pointerType}),true);
})();
"""
def instrument(source):
    a='g.restore();env.frame(draw);'
    assert source.count(a)==1
    return source.replace(a,"window.guideFrame={page,room,guide:s.record.firstGuide,drawer:sceneDrawer?{...sceneDrawer}:null,t:s.t,offset:pageOffset,targets:buttons.map(({x,y,w,h,hit})=>({x,y:y+pageOffset,w,h,custom:!!hit})),labels:window.guideFrameLabels};"+a)
def data(candidate):
    entry=m.compose_entry(base,candidate);s=m.adapt_screen(src) if candidate else src
    assert entry.count(s.encode())==1
    return m.sha(entry),entry.replace(s.encode(),instrument(s).encode(),1)

def test(browser,html,variant,w,h,case):
    ctx=browser.new_context(viewport={'width':w,'height':h},has_touch=True,device_scale_factor=2)
    ctx.add_init_script(HOOK);ctx.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=html) if r.request.url==URL else r.abort())
    pg=ctx.new_page();errors=[];pg.on('pageerror',lambda e:errors.append(str(e)))
    out={'variant':variant,'viewport':[w,h],'case':case,'ok':False,'steps':[],'touches':0,'negative':[]}
    try:
        pg.goto(URL,wait_until='domcontentloaded');pg.wait_for_function('Object.values(assets).every(a=>a.naturalWidth)',timeout=20000)
        pg.clock.install();pg.clock.pause_at(pg.evaluate('Date.now()/1000')+.1);pg.clock.run_for(64)
        out['preloadRaw']=pg.evaluate("localStorage.getItem('kitchen-room-v1')")
        f=lambda:pg.evaluate('guideFrame')
        text=lambda:[q['t'] for q in f()['labels']]
        raw=lambda:pg.evaluate("localStorage.getItem('kitchen-room-v1')")
        state=lambda:json.loads(raw()) if raw() else None
        def tap(x,y,ms=34):
            b=pg.locator('canvas').bounding_box();k=b['width']/360;pg.touchscreen.tap(b['x']+k*x,b['y']+k*y)
            out['touches']+=1;pg.clock.run_for(ms)
        def click(s,exact=False,ms=34):
            fr=f();ls=[q for q in fr['labels'] if q['t']==s or not exact and s in q['t']]
            assert ls,(s,text())
            v=ls[-1];xy=(v['x'],v['y']-5)
            # Paint label location, not synthetic fn call. For an actionable label
            # use the smallest containing actual rect (excluding page-sized dismiss).
            ts=[q for q in fr['targets'] if q['x']<=xy[0]<q['x']+q['w'] and q['y']<=xy[1]<q['y']+q['h']]
            if ts:
                q=min(ts,key=lambda r:r['w']*r['h']);xy=(q['x']+q['w']/2,q['y']+q['h']/2)
            tap(*xy,ms)
        def click_pos(s):
            q=next(q for q in reversed(f()['labels']) if q['t']==s)
            tap(q['x'],q['y']-5)
        def snap(tag):
            fr=f();s=state();r=s['rooms'][s['player']] if s and s.get('player',-1)>=0 else None
            row={'tag':tag,'page':fr['page'],'t':s['t'] if s else None,'guide':s['record'].get('firstGuide') if s else None,'drawGuide':fr['guide'],'drawer':fr['drawer'],'food':r['food'] if r else None,'slots':r['slots'] if r else None,'rawSHA':m.sha(raw()) if raw() else None,'labels':fr['labels'],'targets':fr['targets']}
            out['steps'].append(row);return row
        assert out['preloadRaw'] is None
        click('开始守灶');assert f()['page']=='prepare'
        click('选房入座');assert f()['page']=='mapSelect'
        snap('fresh lobby')
        # Each drawn room target from mapSelect is a real clipped hit rectangle;
        # the four are emitted in source room order. Click fourth visible region.
        rooms=[q for q in f()['targets'] if q['w']>100 and q['h']>100 and not q['custom']]
        assert len(rooms)==4,rooms
        q=rooms[3];tap(q['x']+q['w']/2,q['y']+q['h']/2)
        for _ in range(150):
            if state() and state()['status']=='live' and f()['page']=='workshop' and len(f()['targets'])>0:break
            pg.clock.run_for(34)
        s=state();assert s['player']==3 and s['status']=='live' and f()['page']=='workshop'
        r=s['rooms'][3];assert r['food']==50 and s['t']==0 and s['record']['firstGuide']=='edge'
        near=pg.evaluate("""()=>{const s=JSON.parse(localStorage.getItem('kitchen-room-v1')),r=s.rooms[s.player];return r.floor.map((_,j)=>Rules.nearDoor(r,j))}""")
        assert sum(near)==1;door=near.index(True)
        def tiles():
            tt=[q for q in f()['targets'] if q['custom'] and abs(q['w']-62)<.1 and abs(q['h']-52)<.1]
            assert len(tt)==len(r['slots']),(tt,f()['targets']);return tt
        def tile(j):
            q=tiles()[j];tap(q['x']+q['w']/2,q['y']+q['h']/2);assert f()['drawer']['kind']=='build' and f()['drawer']['slot']==j
        snap('actually seated')
        if case=='skip':
            click('跳过',True);assert state()['record']['firstGuide']=='skipped';before=state()
            tile(door);assert state()['record']['firstGuide']=='skipped';click('喷水器',True)
            assert state()['record']['firstGuide']=='skipped' and state()['rooms'][3]['slots'][door]['type']=='spray'
            assert state()['rooms'][3]['food']==before['rooms'][3]['food']-27
            snap('skip survives true spray purchase')
        else:
            tile(0);z=snap('non-recommended free tile')
            assert z['guide']==('build' if variant=='baseline' else 'edge')
            if variant=='baseline':out['negative'].append('any free slot incorrectly advanced guide to build')
            click('关闭',True);z=snap('close non-recommended');assert z['guide']==('build' if variant=='baseline' else 'edge')
            tile(door);z=snap('recommended door tile');assert z['guide']=='build'
            if variant=='candidate':assert any('3/3 建喷水器27粮' in q['t'] for q in z['labels'])
            click('关闭',True);z=snap('cancel recommended');assert z['guide']==('build' if variant=='baseline' else 'edge')
            if variant=='baseline':out['negative'].append('closing drawer kept misleading 3/3')
            tile(door);click('分类 · 攻击');click('维修',True);click('维修机器人',True)
            z=snap('true repair costs32');assert z['food']==18 and z['t']==0 and z['slots'][door]['type']=='repair',z
            assert z['guide']==('done' if variant=='baseline' else 'edge')
            if variant=='baseline':out['negative'].append('non-spray purchase marked tutorial done with 18 food vs 27 spray')
            tile(0);z=snap('remaining recommended empty tile at insufficient food')
            if variant=='candidate':
                assert z['guide']=='build'
                assert any('3/3 喷27粮 差9' in q['t'] for q in z['labels']),text()
                assert '价27 差9' in text()
            else:
                assert '差 9' in text()
                out['negative'].append('no teaching or true price with missing9 food after false completion')
            before=raw();click_pos('喷水器');assert raw()==before
            snap('disabled true spray not charged')
            for _ in range(32):
                if state()['rooms'][3]['food']>=27:break
                pg.clock.run_for(250)
            before=state();assert before['rooms'][3]['food']>=27
            z=snap('production naturally made spray affordable')
            click('喷水器',True);z=snap('actual spray succeeds')
            assert z['slots'][0]['type']=='spray' and z['guide']=='done'
            assert z['food']==before['rooms'][3]['food']-27
        assert not errors,errors
        out.update(ok=True,actualTrustedTouches=sum(v['trusted'] and v['type']=='touch' for v in pg.evaluate('guideTouches')))
    except Exception as e:
        out['error']=str(e)[:1600];out['traceback']=traceback.format_exc()[-1800:]
        try:out['lastFrame']=pg.evaluate('guideFrame');out['lastState']=pg.evaluate("JSON.parse(localStorage.getItem('kitchen-room-v1'))")
        except Exception:pass
    finally:
        out['pageErrors']=errors;ctx.close()
    return out
log=a.log.resolve();assert log.parent==qa and log.suffix=='.jsonl'
with log.open('x') as o:
    def emit(v):
        o.write(json.dumps(v,ensure_ascii=False)+'\n');o.flush();print({k:v[k] for k in ['variant','viewport','case','ok','touches','error','negative'] if k in v},flush=True)
    with sync_playwright() as pw:
        br=pw.chromium.launch(executable_path=str(chrome),args=['--no-sandbox','--disable-gpu-shader-disk-cache','--disable-cache','--disk-cache-size=1','--media-cache-size=1'])
        try:
            for variant in ['baseline','candidate'] if a.variant=='both' else [a.variant]:
                entry,html=data(variant=='candidate')
                emit({'variant':variant,'entrySHA':entry,'observedSHA':m.sha(html),'rulesSHA':m.RULES_SHA,'sourceSHA':m.SCREEN_SHA,'method':'all fresh actual native touch routes; read-only Canvas labels and hit rectangles; no screenshots'})
                for w,h in [(320,568),(390,844)]:
                    if a.width and a.width!=w:continue
                    for case in ['repair','skip'] if a.case=='both' else [a.case]:
                        emit(test(br,html,variant,w,h,case))
        finally:br.close()
