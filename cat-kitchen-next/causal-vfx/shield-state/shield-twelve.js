/* Input prior legal Stage3 t110 fixture in argv as JSON. All subsequent state
 * changes use unchanged public economy rules. No hidden state changes. */
'use strict';const fs=require('node:fs'),vm=require('node:vm'),ctx=vm.createContext({console});
vm.runInContext(fs.readFileSync(0,'utf8')+';globalThis.R=Rules',ctx);
const R=ctx.R,f=JSON.parse(process.argv[2]),s=f.state,r=s.rooms[3];
function snap(){return {t:s.t,status:s.status,hp:r.hp,door:r.door,food:r.food,count:s.cats.filter(c=>c.room===3&&c.hp>0&&!c.delay).length,shield:r.shield,barrier:r.barrier||0,valveReady:!!r.valveReady,jam:r.wardJammedUntil||0,ward:R.levels(r,'aegis'),valve:R.levels(r,'valve')};}
for(const [slot,type] of [[4,'aegis'],[5,'valve']]){
 let b=snap();if(!R.sell(s,3,slot))throw Error('sell');f.actions.push({name:'sell slot '+slot,before:b,after:snap()});
 b=snap();if(!R.build(s,3,slot,type))throw Error('build');f.actions.push({name:'build '+type,before:b,after:snap()});
}
f.spec.id='twelve-map0';f.summary=snap();console.log(JSON.stringify(f));
