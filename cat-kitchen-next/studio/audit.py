"""Two viewports. Live browser pointer events, aggregate geometry and rule inventory only."""
from pathlib import Path
import sys,runpy,hashlib,re,json,subprocess
from playwright.sync_api import sync_playwright
sys.dont_write_bytecode=True
D=Path(__file__).resolve().parents[1]
B=Path('R50-restored-clean').resolve()
L=runpy.run_path(str(D/'tools/launch-local.py'))
L['validate'](Path('R50-libcheck/kitchen-R50.zip'),B)
old='--old' in sys.argv
stage='11gdrpmfrwhetmtavr' if old else 'studio-20261212'
html,meta,parts=runpy.run_path(str(D/('settlement-audit/assemble-chapter-reward.py' if old else 'studio/assemble.py')))['build_sources'](B,D,D/('settlement-audit' if old else 'studio'))
assert all(meta[k]==v for k,v in L['EXPECTED'][stage].items())
assert L['MEDIA'].findall(html)==L['MEDIA'].findall((B/'play.html').read_text()) and len(L['MEDIA'].findall(html))==45
print(stage,meta['entrySHA256'],flush=True)
js=r"""
;(()=>{const r=module.exports, s=r.create(), A=require('node:assert/strict'), themes=new Set()
let levels=0,rooms=0,pairs=0
for (let i=0;i<27;i++) {
 const m=r.mapLayout(i,2)
 themes.add(m.label)
 A.equal(m.worlds.length,4)
 for(const w of m.worlds){A.ok([w.gate.x,w.gate.y,w.chef.x,w.chef.y].every(Number.isFinite));rooms++}
 for(let j=0;j<m.nodes.length;j++)for(let k=0;k<m.nodes.length;k++)if(j!==k){
  let p=m.route(j,k);A.equal(p[0],j);A.equal(p[p.length-1],k)
  for(let n=1;n<p.length;n++)A.ok(m.links[p[n-1]].includes(p[n]))
  pairs++
 }
}
for(const [id,info] of Object.entries(r.devices)){
 A.ok(info.name&&Number.isFinite(info.cost))
 for(let n=1;n<=r.maxLevel(id);n++){
  let desc=r.effectText(id,n,s.rooms[0])
  A.ok(typeof desc==='string'&&desc.length>0&&!/NaN|undefined/.test(desc),id+' '+n)
  levels++
 }
}
console.log(JSON.stringify({maps:27,topologies:[...themes],rooms,pairs,devices:Object.keys(r.devices).length,levels,cats:new Set(r.cats).size,chapters:r.campaign.length}))
})()
"""
p=subprocess.run(['node','-'],cwd=B/'wechat',input=parts['rules']+'\n'+js,text=True,capture_output=True)
print(p.stdout or p.stderr[-950:],flush=True)
assert not p.returncode
s=parts['screen']
hook='g.restore();env.frame(draw);'
assert s.count(hook)==1
# Test-only access to draw targets. No change to hit tests, save data or navigation.
probe="""
window.checkAtlasStudio=()=>{
 const report={cats:0,attire:0,devices:0,cells:0,missing:0,outside:0,mirrors:0,rigidMistakes:0},prev=g.drawImage;
 let group="",hit=0;
 g.save();g.beginPath();g.rect(0,0,0,0);g.clip();
 g.drawImage=function(img,...a){
  hit++;
  if(a.length===8){
   const [x,y,w,h]=a;
   if(![x,y,w,h].every(Number.isFinite)||x<0||y<0||w<=0||h<=0||x+w>img.width+.001||y+h>img.height+.001)report.outside++;
  }
  if(group==='mirrors'){
   const m=g.getTransform();
   if(Math.abs(Math.abs(m.a)-Math.abs(m.d))>1e-5)report.rigidMistakes++
  }
  return prev.call(g,img,...a)
 };
 function inspect(key,call){hit=0;group=key;call();if(!hit)report.missing++;report[key]++}
 try{
  for(const id of R.cats){
   for(let i=0;i<4;i++)inspect('cats',()=>catArt(id,i,0,0,60));
   for(let dir of [-1,1])for(let ms of [0,55,110,165,220,275,330,385])
    inspect('mirrors',()=>body(id,1,48,80,60,dir,true,{age:ms}));
  }
  for(let j=0;j<outfits.length;j++)for(let i=0;i<4;i++)inspect('attire',()=>chefArt(i,0,0,60,j));
  for(let id of Object.keys(R.devices))inspect('devices',()=>deviceArt(id,0,0,60));
  for(let atlas of [images.catMotion41,images.chefMotion41])
   for(let row=0;row<2;row++)for(let col=0;col<4;col++)inspect('cells',()=>motionCell(atlas,row,col,0,0,60))
 }finally{g.drawImage=prev;g.restore()}
 return report
};
window.infoStudio={name:page,outfits:outfits.length,z:g.getTransform().a,box:buttons.map(b=>[b.x,b.y,b.w,b.h]),height:viewH,fonts:window.words.splice(0)};"""
html=html.replace(s,s.replace(hook,probe+hook))
chrome=Path('R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell').resolve()
url='http://studio-check.invalid/'
init=r"""window.countStudio=0;window.words=[];document.addEventListener('pointerup',e=>{if(e.isTrusted&&e.pointerType==='touch')countStudio++},true);
let c=CanvasRenderingContext2D.prototype,txt=c.fillText;
c.fillText=function(t,x,y,max){let v=this.measureText(String(t)).width,sz=+(this.font.match(/([\d.]+)px/)||[0,0])[1];
 if(this.canvas===document.querySelector('canvas'))words.push([String(t),x,y,+sz.toFixed(2),max&&v>max+1?1:0]);
 return txt.apply(this,arguments)};"""
with sync_playwright() as pw:
 br=pw.chromium.launch(executable_path=str(chrome),args=['--no-sandbox','--disable-gpu-shader-disk-cache','--disable-cache'])
 for w,h in ((320,568),(390,844)):
  p=br.new_page(viewport={'width':w,'height':h},device_scale_factor=2,is_mobile=True,has_touch=True)
  err=[];p.on('pageerror',lambda e:err.append(str(e)));p.add_init_script(init)
  p.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=html) if r.request.url==url else r.abort())
  p.goto(url,wait_until='domcontentloaded');p.set_default_timeout(8500)
  def frame(name):
   p.wait_for_function('n=>window.infoStudio?.name===n',arg=name)
   f=p.evaluate('infoStudio');assert f['outfits']==13
   return f
  def tap(x,y):
   f=p.evaluate('infoStudio');scale=f['z']/2
   p.touchscreen.tap((w-scale*360)/2+x*scale,y*scale)
  try:
   p.wait_for_function('window.infoStudio&&Object.keys(assets).length===36&&Object.values(assets).every(v=>v.naturalWidth)',timeout=25000)
   f=frame('title');H=f['height'];z=f['z']/2
   assert len(f['box'])>=6
   crop=p.evaluate('checkAtlasStudio()');print('CROP',w,crop,flush=True)
   assert not crop['outside'] and not crop['missing'] and (old or not crop['rigidMistakes'])
   def summary(f):
    return [f['name'],len(f['box']),round(min(a[3] for a in f['fonts'])*z,2),sum(a[4] for a in f['fonts'])]
   rows=[summary(f)]
   for i,name in enumerate(['campaign','nightHub','book','wardrobe','prepare']):
    tap(51+86*i,H-94) if i<4 else tap(180,H-183)
    a=frame(name);rows.append(summary(a))
    # Use actual painted return target when present. Other routes begin fresh.
    back=next((v for v in a['fonts'] if v[0] in ['返回','回到大厅','返回大厅','返回首页']),None)
    if back:
     tap(back[1],back[2]-5);frame('title')
    else:
     prev=p.evaluate('countStudio');p.reload(wait_until='domcontentloaded');frame('title');p.evaluate('n=>countStudio+=n',prev)
   assert not err
   print('UI',w,'page/targets/minTextCSS/widthConstrained',rows,'primaryCSS',[round(v*z,2) for v in f['box'][2][2:]],'trusted',p.evaluate('countStudio'),flush=True)
  except Exception:
   print('Fail',err[:2],p.evaluate("window.infoStudio&&[infoStudio.name,infoStudio.fonts.map(v=>v[0]).slice(-10)]"),flush=True);raise
  finally:p.close()
 br.close()
