'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const F=vm.runInNewContext(fs.readFileSync(path.join(__dirname,'frost-state.js'),'utf8')+'\nKitchenFrostState8');
const make=(kind='橘猫')=>({room:0,kind,hp:30,stun:0,walk:0,delay:0,immune:0});
let a=make(),b=make(),s={t:32,status:'live',cats:[a,b]},M=F.create(),ev={},d={t:32,freezeApplied:true,miss:false,iceLevels:1,hpAfterVolley:28,stunAfterVolley:2};
a.stun=2;M.shot(s,a,ev,d,[{actor:a,shotEvent:ev,receipt:d,ice:true,at:1000,duration:300,actualSource:true}],1000);
a.stun--;M.reconcile(s);
assert.equal(M.active(s,a,1299),null);assert.equal(M.active(s,a,1300).source,'ice');
assert.equal(M.active(s,b,1999),null);
s.t=33;a.stun=0;M.reconcile(s);assert.equal(M.active(s,a,2000),null);
a.stun=4;assert.equal(M.active(s,a,2001),null); // generic control not inherited
s.t=36;a.stun=1;M.shot(s,a,ev,{...d,t:36,stunAfterVolley:1},[],3000);a.stun=0;M.reconcile(s);assert.equal(M.active(s,a,3000),null);
for(const delta of [{freezeApplied:false},{miss:true},{iceLevels:0},{hpAfterVolley:0},{revived:true}]){b.stun=1;M.shot(s,b,ev,{...d,t:36,...delta},[],3000);assert.equal(M.active(s,b,5000),null);}
b.stun=0;let c=make(),immune=make();immune.immune=1;s.cats.push(c,immune);
const before=M.beforeGuardian(s,0);assert.ok(before.includes(b)&&before.includes(c)&&!before.includes(immune));
b.stun=3;c.stun=3;let accepted=M.guardian(s,0,before,3100);assert.equal(accepted.length,2);
assert.equal(M.active(s,b,3100).source,'guardian');assert.equal(M.active(s,immune,3100),null);
a.stun=2;M.shot(s,a,ev,{...d,t:36},[],3200);a.stun=1;assert.equal(M.active(s,a,3200).source,'ice'); // known commit, no flight
M.releaseFlightWait(s);assert.equal(M.active(s,a,0).source,'ice');
s.t=37;a.stun=0;b.stun=2;c.stun=5;M.reconcile(s);
assert.equal(M.active(s,a,0),null);assert.equal(M.active(s,b,0).source,'guardian');assert.equal(M.active(s,c,0),null);
c.stun=2;assert.equal(M.active(s,c,0),null); // ambiguous overwritten record never reappears
const fresh={...s,cats:s.cats.map(x=>({...x}))};
assert.equal(M.active(fresh,fresh.cats[1],0),null); // loaded legacy stun, no provenance
const n=F.create(),p=make(),bell=make('长舌猫'),old={t:42,status:'live',cats:[p,bell]};const candidates=n.beforeGuardian(old,0);p.stun=3;n.guardian(old,0,candidates,0);
p.stun=2;old.t++;bell.bellAt=old.t;old.cats=[p];n.reconcile(old);assert.equal(n.active(old,p,0),null); // bell actor pruned this beat
const weak=F.create(),original=make(),replacement=make(),same={t:52,status:'live',cats:[original]};
const eligible=weak.beforeGuardian(same,0);original.stun=3;weak.guardian(same,0,eligible,0);
assert.ok(weak.active(same,original,0));
same.t++;replacement.stun=2;same.cats=[replacement];weak.reconcile(same);
assert.equal(weak.active(same,original,0),null);
assert.equal(weak.active(same,replacement,0),null); // exact same room/stun, different identity
const q=F.geometry(100,240,43,62,612);assert.ok(q&&q.rect[2]<20&&q.rect[3]<5&&q.alpha===.86);
assert.equal(F.geometry(1,240,43,62,612),null);assert.equal(F.geometry(100,613,43,62,612),null);
const roster=F.layout([{actor:a,x:100,y:240,size:43},{actor:b,x:100,y:240,size:43},{actor:c,x:134,y:240,size:43}],62,612);
assert.equal(roster.length,2);assert.equal(roster[0].actor,a);assert.equal(roster[1].actor,c);
let depth=0,stroke=0,fill=0;
const g={globalAlpha:1,save(){depth++},restore(){depth--},beginPath(){},moveTo(){},lineTo(){},stroke(){stroke++;assert.equal(this.strokeStyle,'#d0edf2')},fill(){fill++}};
F.paint(g,q);assert.equal(depth,0);assert.equal(stroke,1);assert.equal(fill,0);
console.log('Causal frost: receipt/visual onset, post-decrement/immune/miss/revive, guardian-only targets, expiry, bell/prune, old save, same-session return, bounded no-fill non-overlap pass');
