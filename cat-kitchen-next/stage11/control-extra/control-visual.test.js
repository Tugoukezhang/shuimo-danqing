'use strict';
const A=require('node:assert/strict'),M=require('./control-visual'),m=M.create();
const cat=(kind='掘地猫',hp=28)=>({kind,room:0,dig:5,stun:0,hp,walk:0,immune:0});
const a=cat(),other=cat(),immune={...cat('锅盖猫'),immune:2},r={hp:63,door:89,slots:[{type:'pouch',level:1},{type:'strainer',level:1},{type:'netweight',level:1}]},s={status:'live',t:33,cats:[a,other,immune],rooms:[r]};
let b=m.beforeNet(s,0);a.dig=0;a.stun=4;a.hp=25;a.hitAt=33;r.hp=65;r.door=90;
const receipt=m.net(s,b,100);A.equal(receipt.actor,a);A.equal(receipt.damage,3);A.deepEqual(receipt.receipts.map(v=>[v.target,v.gain,v.sourceSlots[0].slot,v.stage]),[['chef',2,0,'manual-net'],['door',1,1,'manual-net']]);
A(m.active(s,a,100).active&&m.active(s,a,100).net&&!m.active(s,other,100));A(m.active(s,a,439).net&&!m.active(s,a,440).net);A(m.active(s,a,459).active&&!m.active(s,a,460).active&&m.active(s,a,460).sameBeat);
A.deepEqual(m.active(s,a,130),m.active(s,a,130)); // same paused active clock
const freeze=m.beforeChill([other]);other.stun=3;other.hp=25;other.hitAt=33;A(m.chill(s,other,freeze.get(other),500));A(!m.active(s,other,500).net&&m.active(s,other,500).active&&!m.active(s,immune,500));
s.t=34;other.hitAt=34;A.equal(m.active(s,other,520),null); // another actual later hit not suppressed
m.clear();A.equal(m.active(s,a,120),null);
const floor=cat('掘地猫',1),q={status:'live',t:1,rooms:[{hp:65,door:0,slots:r.slots}],cats:[floor]};b=m.beforeNet(q,0);floor.dig=0;floor.stun=4;const x=m.net(q,b,0);
A.equal(x.damage,0);A.equal(x.receipts.length,0);A(m.active(q,floor,10).net&&!m.active(q,floor,10).active);
const pre=m.beforeChill([floor]);A(!m.chill(q,floor,pre.get(floor),20)); // prior stun / no damage
const dup=cat(),third=cat();q.cats=[dup,third];b=m.beforeNet(q,0);dup.dig=third.dig=0;dup.stun=third.stun=4;A.equal(m.net(q,b,20),null); // ambiguous no fabricated target
for(const size of [25,50,100]){const cue=M.geometry(100,200,size,20,70,600);A(cue&&cue.rect[2]<=19.25&&cue.rect[3]<=5.25&&cue.alpha<.78);A(!M.geometry(1,200,size,20,70,600));}
A(M.geometry(100,200,50,0,70,600)&&!M.geometry(100,200,50,340,70,600));
console.log('PASS: exact actual identity/caps, no false damage or duplicate cue, latest hit, active lifetime, session clear and clipped shape');
