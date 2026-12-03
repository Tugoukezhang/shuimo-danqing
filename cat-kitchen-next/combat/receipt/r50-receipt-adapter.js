'use strict';
// Reversible in-memory composition against the exact current aid-composed
// rules. Only short host anchors and newly authored observer calls are here.
const {createHash}=require('node:crypto');
const HOST_HASH='1df141b57568b8bc01234e3b30d27dcba57f1091c869cf0100bc4cede1d44437';
const hash=text=>createHash('sha256').update(text).digest('hex');
const start='function second(s,visual){',end='function fitPatrol(';
const sourcePoint='mapLayout(s.map,s.layoutVersion||1).worlds[c.room].position(c,0)';
const after=(anchor,added)=>[anchor,anchor+added];
const before=(anchor,added)=>[anchor,added+anchor];
const contactPublish=active=>'if(contactProbeV1)visual.contactResultMeta(c,s.contacts[contactProbeV1.index],KitchenBattleReceiptV1.endContact(contactProbeV1,r,c,s.contacts[contactProbeV1.index],'+(active?'null,true':'damage,false')+'));';
const edits=[
  after('const oldHp=c.hp;', '\n const shotProbeV1=typeof visual?.shotResultMeta==="function"?KitchenBattleReceiptV1.beginShot({t:s.t,actor:c,hpBefore:oldHp}):null;'),
  after("c.hp-=airflow*2+(s.t<=r.stickyUntil?3*levels(r,'torch'):0);",'\n if(shotProbeV1)shotProbeV1.afterPassive=c.hp;'),
  before('if(visual&&(waterLevels||ice))','if(shotProbeV1){shotProbeV1.afterVolley=c.hp;shotProbeV1.stunAfterVolley=c.stun||0;}\n '),
  ['visual(event);}','visual(event);if(shotProbeV1)shotProbeV1.event=event;}'],
  before('if(c.hp<=0){if(trailOn(s))','if(shotProbeV1?.event)visual.shotResultMeta(c,shotProbeV1.event,KitchenBattleReceiptV1.endShot(shotProbeV1,c,{index:s.shots.length-1,waterLevels,iceLevels:ice,worldPoint:'+sourcePoint+'}));\n '),
  after('const pressure=c.pressure===true;c.pressure=false;', '\n const contactProbeV1=typeof visual?.contactResultMeta==="function"?KitchenBattleReceiptV1.beginContact({t:s.t,index:s.contacts.length-1,room:r,actor:c,nominalTarget:target,attackKind:slam?"slam":pressure?"pressure":"normal",worldPoint:'+sourcePoint+'}):null;'),
  ["if(r.shield){if(s.net)s.net=Math.max(0,s.net-levels(r,'pedal'));continue;}","if(r.shield){if(s.net)s.net=Math.max(0,s.net-levels(r,'pedal'));"+contactPublish(true)+'continue;}'],
  after("if(r.valveReady&&levels(r,'valve')){",'if(contactProbeV1){contactProbeV1.valveUsed=true;contactProbeV1.valveInput=damage;}'),
  after('r.valveReady=false;','if(contactProbeV1)contactProbeV1.valveReduction=contactProbeV1.valveInput-damage;'),
  after('if(r.barrier>0){','\n  if(contactProbeV1)contactProbeV1.barrierInput=r.barrier;'),
  after('const absorbed=Math.min(damage,r.barrier);','if(contactProbeV1){contactProbeV1.barrierJammedOff=contactProbeV1.barrierInput-r.barrier;contactProbeV1.barrierAbsorbed=absorbed;}'),
  ["s.notice='门已破，请主动重建';}}\n }","s.notice='门已破，请主动重建';}}\n "+contactPublish(false)+'\n }']
];
const prefix=moduleText=>'/* independent battle receipt: begin */\n'+moduleText+'\n/* independent battle receipt: end */\n';
function mutateScope(source,operations){
  const from=source.indexOf(start),to=source.indexOf(end,from);
  if(from<0||to<0)throw Error('unrecognized second scope');
  let scope=source.slice(from,to);
  for(const [a,b] of operations){
    if(scope.split(a).length!==2)throw Error('ambiguous or missing receipt anchor: '+a.slice(0,48));
    scope=scope.replace(a,b);
  }
  return source.slice(0,from)+scope+source.slice(to);
}
function applyReceipts(source,moduleText){
  if(hash(source)!==HOST_HASH)throw Error('receipt host hash mismatch');
  if(!moduleText.includes('const KitchenBattleReceiptV1 ='))throw Error('receipt module absent');
  return prefix(moduleText)+mutateScope(source,edits);
}
function revertReceipts(composed,moduleText){
  const head=prefix(moduleText);
  if(!composed.startsWith(head))throw Error('receipt module prefix mismatch');
  const original=mutateScope(composed.slice(head.length),edits.slice().reverse().map(([a,b])=>[b,a]));
  if(hash(original)!==HOST_HASH)throw Error('receipt restoration hash mismatch');
  return original;
}
module.exports={HOST_HASH,applyReceipts,revertReceipts};
