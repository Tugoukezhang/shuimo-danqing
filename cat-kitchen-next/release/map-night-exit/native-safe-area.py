"""Exact Stage4 native host: numeric wx boundary mock, no drawing/assets."""
from pathlib import Path
import runpy,hashlib,subprocess,json
D=Path(__file__).resolve().parent;ROOT=D.parents[2];K=ROOT/'kitchen-next-20261203';G=K/'restore-git-game-22c99c9'
_,m,c=runpy.run_path(str(G/'assemble-game.py'))['build_sources'](ROOT/'R50-restored-clean',K/'restore-git-ui-8f2ad82',G)
n=c['native'];h=hashlib.sha256(n.encode()).hexdigest();assert h==m['nativeSHA256']=='85e25247a37aec1f8192cada95454fbfa60b1cf58ac8bcedd0dd4c235812e881'
js=r'''const fs=require('fs'),vm=require('vm'),a=require('node:assert/strict'),src=fs.readFileSync(0,'utf8');
const result=[];for(const [width,height,dpr,insets,cap] of [[320,568,2,[4,44,4,34],61],[390,844,3,[4,44,4,34],63],[320,568,3,[12,74,12,48],90],[390,844,2,[18,96,18,62],108],[320,568,2,[0,0,0,0],0],[390,844,3,[0,0,0,0],0]]){
 const [l,t,r,b]=insets,safe={left:l,top:t,right:width-r,bottom:height-b};let handlers={},canvas={},env,events=[],storage={};
 const input=['pointerStart','pointerMove','pointerEnd','pointerCancel','hide','tap'];
 const wx={createCanvas:()=>canvas,getSystemInfoSync:()=>({windowWidth:width,windowHeight:height,pixelRatio:dpr,safeArea:safe}),getMenuButtonBoundingClientRect:()=>({bottom:cap}),getStorageSync:k=>storage[k],setStorageSync:(k,v)=>{storage[k]=v},createImage:()=>({}),loadSubpackage:()=>{},onShow:f=>handlers.show=f,onHide:f=>handlers.hide=f,onTouchStart:f=>handlers.start=f,onTouchMove:f=>handlers.move=f,onTouchEnd:f=>handlers.end=f,onTouchCancel:f=>handlers.cancel=f};
 vm.runInNewContext(src,{wx,require:k=>k==='./screen'?((c,e)=>{env=e;return Object.fromEntries(input.map(k=>[k,(...v)=>events.push([k,...v])]))}):{},requestAnimationFrame:()=>{},setTimeout:()=>1,clearTimeout:()=>{}});
 const y=Math.max(t,cap?cap+3:0),s=Math.min((width-r-l)/360,(height-b-y)/640),x=l+((width-r-l)-360*s)/2,H=(height-b-y)/s;
 function check(mode,ratio){const vp=env.viewport;a.ok(Math.abs(vp.x-x*ratio)<1e-8&&Math.abs(vp.y-y*ratio)<1e-8&&Math.abs(vp.width-360*s*ratio)<1e-8&&Math.abs(vp.height-(height-b-y)*ratio)<1e-8);a.ok(vp.x/ratio>=l-1e-8&&vp.y/ratio>=t&&((vp.x+vp.width)/ratio)<=width-r+1e-8&&((vp.y+vp.height)/ratio)<=height-b+1e-8);const info={mode,canvas:[canvas.width,canvas.height],viewport:[vp.x,vp.y,vp.width,vp.height]};
  const point=(lx,ly)=>({clientX:x+s*lx,clientY:y+s*ly});events=[];handlers.start({touches:[point(179,71)]});handlers.move({touches:[point(202,98)]});handlers.end({touches:[],changedTouches:[point(202,98)]});a.deepEqual(events.map(v=>[v[0],...v.slice(1).map(z=>Math.round(z*100000)/100000)]),[['pointerStart',179,71],['pointerMove',202,98],['pointerEnd',202,98]]);info.touch=events;
  events=[];handlers.start({touches:[point(180,100)]});handlers.start({touches:[point(180,100),point(210,120)]});handlers.end({touches:[point(180,100)]});handlers.end({touches:[],changedTouches:[point(180,100)]});a.ok(!events.some(e=>e[0]==='pointerEnd'));a.ok(events.some(e=>e[0]==='pointerCancel'));info.multitouch=events.map(v=>v[0]);
  return info;
 }
 const high=check('high',dpr);env.quality.set('low');const low=check('low',Math.min(dpr,1.25));env.quality.set('high');const restored=check('high',dpr);a.deepEqual(restored,high);a.equal(storage['kitchen-quality-v1'],'high');result.push({width,height,dpr,safe,cap,scale:s,logicalHeight:H,physical44:44*s,physical28:28*s,high,low,restored});
}console.log(JSON.stringify(result));'''
r=json.loads(subprocess.check_output(['node','-e',js],input=n,text=True));print(json.dumps({'nativeSHA':h,'kind':'native wx host boundary mock; not real wx or actual app dispatch','cases':r},ensure_ascii=False))
