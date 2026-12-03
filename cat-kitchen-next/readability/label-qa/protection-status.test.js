/* Synthetic unit state cases verify actual presenter read predicate + exact
 * map label function passed on stdin. Not a native hit/jam recording. */
'use strict';const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const src=fs.readFileSync(0,'utf8'),mod=fs.readFileSync(process.argv[2],'utf8'),map=src.match(/function mapLabel44\(x,y,w,h,name,status,protectedStatus=false\)\{[\s\S]*?\n \}/)[0];
const c=vm.createContext({rects:[],texts:[],sceneTop:62,sceneBottom:600});
vm.runInContext(mod+'\n'+map+
  "\nconst panel=(...a)=>rects.push(a),fitText=(...a)=>texts.push(a);globalThis.read=KitchenProtectionState.read;globalThis.paint=(p)=>{rects.length=0;texts.length=0;mapLabel44(10,100,160,150,'我 · 灶','门90 厨65 猫6',p);return JSON.parse(JSON.stringify({rects,texts}));};",c);
const s={t:20,status:'live'},r={hp:65,shield:0,barrier:0,valveReady:false,aegis:1,valve:1,wardJammedUntil:0};
const R={trailRoomActive:(_,i)=>!!i,levels:(x,k)=>x[k]||0};
const guard=(s,r,active=true,travelling=false)=>!travelling&&c.read(s,r,R.trailRoomActive(s,+active),R.levels).length>0;
const cases=[
 [s,r,true,false,false],
 [s,{...r,shield:5},true,false,true],
 [s,{...r,barrier:12},true,false,true],
 [s,{...r,barrier:12,wardJammedUntil:24},true,false,true],
 [s,{...r,wardJammedUntil:24},true,false,false],
 [s,{...r,valveReady:true},true,false,true],
 [s,{...r,valveReady:true,valve:0},true,false,false],
 [s,{...r,shield:5,hp:0},true,false,false],
 [s,{...r,shield:5},false,false,false],
 [{...s,status:'won'},{...r,shield:5},true,false,false],
 [s,{...r,shield:5},true,true,false]
];
for(const [s,r,a,t,x] of cases)assert.equal(guard(s,r,a,t),x);
const protectedPaint=c.paint(true),plain=c.paint(false),lobby=c.paint(undefined);
assert.deepEqual(protectedPaint.rects,plain.rects);
assert.deepEqual(protectedPaint.texts[0],plain.texts[0]);
assert.equal(protectedPaint.texts[1][4],10);
assert.equal(plain.texts[1][4],12);
assert.equal(protectedPaint.texts[1][1],plain.texts[1][1]-1);
assert.deepEqual(lobby,plain);
console.log('17 exact-render function and committed state predicate assertions passed; no pixels');
