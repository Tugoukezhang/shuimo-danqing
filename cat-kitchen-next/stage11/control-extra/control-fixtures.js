// Exact Rules are provided by in-memory Stage10 composer. No HP/door/dig,
// immunity, stun or resource assigned. Controlled simultaneous arrangement
// copies genuine naturally spawned templates; actual rule beats apply damage.
(()=>{
 'use strict';
 const R=Rules,cp=x=>JSON.parse(JSON.stringify(x));
 const A=(v,msg)=>{if(!v)throw Error(msg||'assert')};
 function start(kind){
  const s=R.create(0,false,{wins:0,rounds:0,muted:true,firstGuide:'skipped'});
  R.seat(s,0);A(s.status==='live'&&s.player===0,'seat');s.workshop=true;s.sceneUIVersion=42;s.rooms.forEach((r,i)=>r.worldRoom=i);s.openingCat=kind;
  return s;
 }
 function template(kind,t){
  const s=start(kind);while(s.t<t&&s.status==='live')R.second(s);
  const a=s.cats.find(c=>c.kind===kind&&c.room===0);A(a,kind);return cp(a);
 }
 const s=start('长舌猫'),order=['pouch','strainer','netweight','shaver'];A(R.finance(s,false),'finance');
 let j=0;const purchases=[];while(s.t<32){while(j<order.length&&R.build(s,0,j,order[j])){purchases.push({t:s.t,slot:j,type:order[j]});j++;}R.second(s);}
 A(j===4,'all legal builds');
 const orange=template('橘猫',32),dig=template('掘地猫',32),immune=template('锅盖猫',32),walking=template('掘地猫',30);
 A(!orange.walk&&!dig.walk&&dig.dig>0&&immune.immune>0&&walking.walk>0,'real arrived/immune/walking template semantics');
 // Actual next rule second: original long tongue bites chef and independently
 // the genuine arrived orange attacks door. No artificial HP/door assignment.
 s.cats.push(orange);R.second(s);A(s.t===33&&s.status==='live'&&s.rooms[0].hp===56&&s.rooms[0].door===78,'real combined damage');
 s.cats.push(cp(dig),cp(immune),cp(dig),cp(walking));
 const initial=R.restore(cp(s)),q=R.restore(cp(initial));const idx=q.cats.findIndex(c=>c.room===0&&c.dig>0&&!c.walk&&!c.stun&&!c.immune);
 A(idx>=0,'real net target');A(R.action(q,0,'net'),'actual net');const afterNet=cp(q);
 A(q.cats[idx].dig===0&&q.cats[idx].stun===4&&q.cats[idx].hp===initial.cats[idx].hp-3,'net actual damage');
 A(q.rooms[0].door===83&&q.rooms[0].hp===60,'strainer+pouch actual gains');
 const chill=q.cats.map((c,i)=>({c,i})).filter(({c})=>c.room===0&&!c.walk&&!c.delay&&!c.stun&&!c.immune&&c.hp>0).map(x=>x.i);
 A(chill.length===3,'three eligible');A(R.invokeGuardian(q,0,'chill'),'actual chill');const afterChill=cp(q);
 A(chill.every(i=>q.cats[i].stun===3&&q.cats[i].hp===afterNet.cats[i].hp-3),'shaver actual chip');A(q.cats[idx].stun===4,'net not frost');
 console.log(JSON.stringify({method:'actual Rule-created classic room, four legal purchases, two natural arrived templates actual beat damage, controlled copies for simultaneous interruption+eligible/ineligible cats',purchases,templates:{orange,dig,immune,walking},initial,afterNet,afterChill,netId:idx,chillIds:chill,ids:initial.cats.map((c,i)=>({i,kind:c.kind,hp:c.hp,room:c.room,walk:c.walk,dig:c.dig,immune:c.immune}))}));
})();
