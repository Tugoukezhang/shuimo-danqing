// Called inside exact Stage7 Rules VM. Controlled density uses copies of
// actual spawned actors, legal economy/build and an actual net action.
function frostFixtures(Rules){
 const cp=s=>JSON.parse(JSON.stringify(s)),check=(p,msg)=>{if(!p)throw Error(msg)};
 function start(kind='橘猫'){
  const s=Rules.create(18,false,{wins:0,rounds:0,firstGuide:'done',outfit:0,muted:true});
  check(Rules.trailCalibrate(s,'standard',101),'calibration');
  Rules.trailLobbyInit(s);Rules.trailLobbyAim(s,3);
  for(let j=0;j<100&&s.status==='seat';j++)Rules.trailLobbyStep(s,.08);
  check(s.status==='live'&&s.player===0,'seat');
  s.workshop=true;s.sceneUIVersion=42;delete s.foyer;
  s.rooms.forEach((r,i)=>{r.worldRoom=i;r.worldMap=s.map;r.layoutVersion=s.layoutVersion});
  s.openingCat=kind;return s;
 }
 const kinds=['橘猫','锅盖猫','蒸汽猫','掘地猫','回声猫','穿堂猫','米袋猫','雪团猫','纸鸢猫'];
 const templates={};
 for(const k of kinds){const s=start(k);while(s.t<30)Rules.second(s);let c=s.cats.find(a=>a.kind===k&&a.room===0);check(c,k);templates[k]=cp(c);}
 function make(n){
  const s=start();check(Rules.finance(s,false),'finance');while(s.t<31)Rules.second(s);
  for(const [i,k]of ['ice','ice','ice','power'].entries())check(Rules.build(s,0,i,k),'build '+k+' '+s.rooms[0].food);
  const roster=['橘猫','锅盖猫','蒸汽猫','掘地猫','回声猫','穿堂猫'];
  if(n===12)roster.push('米袋猫','雪团猫','橘猫','回声猫','纸鸢猫','橘猫');
  s.cats=roster.map((k,i)=>({...cp(templates[k]),room:0,walk:i===n-1?templates[k].walk:0,delay:0,inside:false,entryStep:0,dig:k==='掘地猫'?templates[k].dig:0,spawnAt:30}));
  check(Rules.action(s,0,'net'),'actual generic net');
  const initial=Rules.restore(cp(s)),after=Rules.restore(cp(initial)),ids=new Map(after.cats.map((x,i)=>[x,i])),shots=[];
  const cb=()=>{};cb.actorMeta=true;cb.shotResultMeta=(actor,event,d)=>shots.push({id:ids.get(actor),kind:actor.kind,detail:d});
  Rules.second(after,cb);
  check(after.t===32&&after.status==='live','first beat '+after.status);
  check(shots.some(q=>q.detail.freezeApplied&&q.detail.stunAfterVolley===2),'no true freeze '+JSON.stringify(shots));
  check(shots.some(q=>q.kind==='锅盖猫'&&q.detail.iceLevels>0&&!q.detail.freezeApplied&&!q.detail.miss),'no immunity '+JSON.stringify(shots));
  check(shots.some(q=>q.kind==='蒸汽猫'&&q.detail.iceLevels>0&&q.detail.miss&&!q.detail.freezeApplied),'no miss '+JSON.stringify(shots));
  const frozen=after.cats.filter(c=>c.stun>0),eligible=after.cats.filter(c=>c.hp>0&&!c.walk&&!c.delay&&!c.stun&&!c.immune&&c.room===0);
  const predicted=cp(after);check(Rules.invokeGuardian(predicted,0,'chill'),'actual guardian ready');const guardian=cp(predicted);
  const expiry=[];for(let j=0;j<3;j++){Rules.second(predicted);expiry.push(cp(predicted));}
  check(expiry.every(q=>q.status==='live'),'expiry loses '+JSON.stringify(expiry.map(x=>[x.t,x.status])));
  return {n,initial,after,shots,guardian,expiry,eligible:eligible.map(c=>ids.get(c)),netId:3,knownShot:shots.filter(q=>q.detail.freezeApplied).map(q=>q.id)};
 }
 return [make(6),make(12)];
}
