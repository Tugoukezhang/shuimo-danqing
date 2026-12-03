'use strict';
// Local use only: the supplied original stays on disk unchanged. Load the
// independent addition in memory, and compare actual original rule APIs.
const fs=require('node:fs'), path=require('node:path'), Module=require('node:module');
const {createHash}=require('node:crypto'), A=require('node:assert/strict');
const {applyR50,revertR50,HOST_HASH}=require('./r50-aid-adapter');
const hostPath=path.resolve(process.argv[2]||'R50-restored-clean/wechat/rules.js');
const source=fs.readFileSync(hostPath,'utf8');
const moduleText=fs.readFileSync(path.join(__dirname,'aid-priority.js'),'utf8');
const sha=x=>createHash('sha256').update(typeof x==='string'?x:JSON.stringify(x)).digest('hex');
A.equal(sha(source),HOST_HASH);
const composed=applyR50(source,moduleText);A.equal(revertR50(composed,moduleText),source);
A.throws(()=>applyR50(composed,moduleText),/hash/);
A.throws(()=>applyR50(source+'\n',moduleText),/hash/);
A.throws(()=>revertR50(composed+'\n',moduleText),/hash/);
function load(text){
 const m=new Module(hostPath,module);m.filename=hostPath;m.paths=Module._nodeModulePaths(path.dirname(hostPath));m._compile(text,hostPath);return m.exports;
}
const base=load(source),next=load(composed),cp=x=>JSON.parse(JSON.stringify(x));
const hashState=s=>sha(cp(s)),equal=(a,b)=>A.deepEqual(cp(a),cp(b));
function start(R,{own=0,map=0,tier='novice',seed=101}={}){
 const s=R.create(map,false,{wins:0,rounds:0});A(R.trailCalibrate(s,tier,seed));
 R.trailLobbyInit(s);A(R.trailLobbyAim(s,3+own));
 for(let n=0;n<100&&s.status==='seat';n++)R.trailLobbyStep(s,.08);
 A.equal(s.status,'live');A.equal(s.player,own);
 // Actual scene metadata applied by the original entry after a legal seat.
 // No direct food, HP, enemy, time, occupancy or outcome writes.
 s.rooms.forEach((r,i)=>r.worldRoom=i);s.workshop=true;s.sceneUIVersion=42;delete s.foyer;
 return s;
}
function aid(R,s,i,j,type){
 const payer=s.rooms[s.player],room=s.rooms[i],p=payer.food,h=room.food,price=R.constructionCost(room,j,type,room.slots[j]?room.slots[j].level+1:1);
 A(R.build(s,i,j,type));A.equal(payer.food,p-price);A.equal(room.food,h);
 return {t:s.t,player:s.player,helper:i,slot:j,type,price,payerBefore:p,payerAfter:payer.food,helperBefore:h,helperAfter:room.food};
}
function summarize(R,s,i){
 const r=s.rooms[i];return {t:s.t,stateSHA:hashState(s),player:s.player,occupancy:s.trail.occupancy,helper:i,helperFood:r.food,playerFood:s.rooms[s.player].food,slots:cp(r.slots),spray:R.levels(r,'spray'),status:s.status,seed:s.trail.cal.seed};
}
function ordinary(R,gift){
 const s=start(R),h=s.trail.occupancy.indexOf('helper'),aidLog=gift?[aid(R,s,h,0,gift)]:[],states=[],beats=[];
 states.push(cp(s));beats.push(summarize(R,s,h));
 for(let k=0;k<40;k++){A.equal(s.status,'live');R.second(s);states.push(cp(s));if(s.t%10===0)beats.push(summarize(R,s,h));}
 return {h,aidLog,states,beats};
}
const noAidB=ordinary(base),noAidN=ordinary(next),sprayB=ordinary(base,'spray'),sprayN=ordinary(next,'spray'),gardenB=ordinary(base,'garden'),gardenN=ordinary(next,'garden');
equal(noAidB.states,noAidN.states);equal(sprayB.states,sprayN.states);
equal(gardenB.aidLog,gardenN.aidLog);equal(gardenB.states.slice(0,10),gardenN.states.slice(0,10));
const gA=gardenB.beats[1],gB=gardenN.beats[1];
A.equal(gA.slots[0].type,'garden');A.equal(gB.slots[0].type,'garden');
A.equal(gA.slots[1].type,'power');A.equal(gA.spray,0);
A.equal(gB.slots[1].type,'spray');A.equal(gB.spray,1);
A.equal(gA.helperFood-gB.helperFood,base.constructionCost(gardenB.states[9].rooms[gardenB.h],1,'spray',1)-base.constructionCost(gardenB.states[9].rooms[gardenB.h],1,'power',1));
A.equal(gA.playerFood,gB.playerFood);A.equal(gA.seed,gB.seed);
A.equal(gardenB.beats.find(x=>x.spray).t,40);A.equal(gardenN.beats.find(x=>x.spray).t,10);

function full(R){
 const s=start(R,{own:1}),h=s.trail.occupancy.indexOf('helper');A.equal(h,0);A.equal(s.rooms[h].slots.length,5);
 // Borrow through the real API, four legal aids at t0, one at t5.
 A(R.finance(s,false));const log=[],states=[];
 for(let j=0;j<4;j++)log.push(aid(R,s,h,j,'gutter'));
 states.push(cp(s));
 for(let k=0;k<5;k++){R.second(s);states.push(cp(s));}
 log.push(aid(R,s,h,4,'gutter'));A(s.rooms[h].slots.every(Boolean));states.push(cp(s));
 for(let k=0;k<5;k++){R.second(s);states.push(cp(s));}
 A.equal(s.rooms[h].slots[0].level,2);
 return {log,states,final:summarize(R,s,h)};
}
const fullB=full(base),fullN=full(next);equal(fullB.states,fullN.states);equal(fullB.log,fullN.log);

// Insufficient funds is a legitimate pre-existing old live save; produce it
// entirely with the original model, including actual relay transfers, then
// restore that identical raw state in both models at t39 before the AI beat.
const relay=ordinary(base,'relay'),old=relay.states[39],h=relay.h;
A.equal(old.rooms[h].food,24);A.equal(base.levels(old.rooms[h],'spray'),0);A.equal(old.rooms[h].slots.indexOf(null),4);
const insuffB=base.restore(cp(old)),insuffN=next.restore(cp(old));equal(insuffB,insuffN);
const price=base.constructionCost(insuffB.rooms[h],4,'spray',1);A.equal(price,27);
base.second(insuffB);next.second(insuffN);equal(insuffB,insuffN);A.equal(insuffN.t,40);A.equal(insuffN.rooms[h].slots[4],null);A.equal(insuffN.rooms[h].food,24);

// Full legal no-aid advanced round: emergency shield is actually reached.
// No fixed winner or altered resources. Stop at the ordinary rules terminal.
function emergency(R){
 const s=start(R,{tier:'advanced'}),r=s.rooms[s.player],trace=[],emergencies=[];
 for(let k=0;k<120&&s.status==='live';k++){
  if(!r.door)R.action(s,s.player,'door');
  if(r.hp<40)R.invokeGuardian(s,s.player,'heal');
  for(const type of ['spray','power','repair','ice']){
   const j=r.slots.indexOf(null);if(j>=0&&!R.levels(r,type))R.build(s,s.player,j,type);
  }
  const j=r.slots.findIndex(v=>v?.type==='spray'&&v.level<4);if(j>=0)R.build(s,s.player,j,'spray');
  const before=s.rooms.map(x=>({door:x.door,hp:x.hp,shield:x.shield,food:x.food}));
  R.second(s);trace.push(cp(s));
  s.rooms.forEach((room,i)=>{
   if(i===s.player||s.trail.occupancy[i]!=='helper')return;
   if(before[i].door===0&&room.door>0||!before[i].shield&&room.shield){
    emergencies.push({t:s.t,room:i,before:before[i],after:{door:room.door,hp:room.hp,shield:room.shield,food:room.food}});
   }
  });
 }
 A(emergencies.length>0);return {trace,emergencies,terminal:{t:s.t,status:s.status,stateSHA:hashState(s)}};
}
const emergencyB=emergency(base),emergencyN=emergency(next);
equal(emergencyB.trace,emergencyN.trace);equal(emergencyB.emergencies,emergencyN.emergencies);
A.equal(sha(fs.readFileSync(hostPath,'utf8')),HOST_HASH);

console.log(JSON.stringify({
 scope:'Legal R50 actual rule model only; independent new module composed in memory. No host source/assets copied or written; no browser, no human play.',
 hostSHA:HOST_HASH,composedSHA:sha(composed),policySHA:sha(moduleText),revertExact:true,rejectWrongAndDoubleHost:true,
 independentApi: 'host explicitly supplies slots, primary type, wallet and real price callback; returns delegate/defer/build',
 noAid:{exactWholeStates:noAidB.states.length,beats:noAidB.beats},
 preAidSpray:{exactWholeStates:sprayB.states.length,aid:sprayB.aidLog,beats:sprayB.beats},
 gardenAid:{equalBeforeFirstScheduledBuild:10,aid:gardenB.aidLog,baselineBeats:gardenB.beats,adaptedBeats:gardenN.beats,baselineFirstSpray:40,adaptedFirstSpray:10,actualHostPrice:27,unchangedAidGift:true},
 fullInventory:{exactWholeStates:fullB.states.length,aid:fullB.log,final:fullB.final},
 insufficientRestoredLegalSave:{origin:'original R50 legal relay aid t0 + normal 39 seconds',priorSHA:hashState(old),t39HelperFood:24,ownProductionAtNextBeat:2,realQuote:price,t40Exact:true,t40HelperFood:insuffN.rooms[h].food,t40Slot4:insuffN.rooms[h].slots[4],stateSHA:hashState(insuffN)},
 emergency:{exactWholeStates:emergencyB.trace.length,actualEvents:emergencyB.emergencies,terminal:emergencyB.terminal},
 knownLimits:'No actual UI integration, no arbitrary host transformation, no artwork or external data.'
},null,2));
