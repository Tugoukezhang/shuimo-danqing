'use strict';
const A=require('node:assert/strict'),K=require('./night-controls');
for(const [w,h,scale] of [[250.875,446,.696875],[275.625,490,.765625],[366,722,366/360],[382,766,382/360],[319.5,568,319.5/360]]){
 let reads=0,c={width:Math.round(w*2),height:Math.round(h*2),getBoundingClientRect(){reads++;return {width:w,height:h};}};
 const m=K.createMetrics(c),x=m.read(),H=h/scale,l=K.layout(H,x.hit);A.equal(reads,1);A.deepEqual(m.read(),x);A.equal(reads,1);
 A(Math.abs(x.cssScale-scale)<1e-10);const rects=[l.focus,l.pause,...l.actions];for(const r of rects){A(Math.min(r.w,r.h)*scale>=44);A(r.x>=0&&r.x+r.w<=360&&r.y>=0&&r.y+r.h<=H);}
 A(l.focus.x+l.focus.w<=l.pause.x&&l.focus.y+l.focus.h<=l.top);
 A(l.actions.every(r=>r.y>=l.footer));A(l.actions.every((r,i)=>i===0||l.actions[i-1].x+l.actions[i-1].w<=r.x));
 A(l.footer>l.top);A(l.statusW<l.focus.x);A(l.group>50);
 c.width+=1;m.read();A.equal(reads,2);
}
const native=K.createMetrics({width:700,height:1240});A.deepEqual(native.read(),{hit:68,cssScale:null});A.equal(K.layout(640,68).top,70);A.equal(K.layout(640,68).footer,570);
const fallback=K.createMetrics({width:1,height:1,getBoundingClientRect(){throw new Error('no CSS')}});
A.equal(fallback.read().hit,68);
console.log('PASS moderate/extreme/zero-safe, physical bounds and no overlap, CSS lookup caching and native fallback');
