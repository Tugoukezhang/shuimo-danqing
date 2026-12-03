"use strict";
const assert=require("node:assert/strict");
const F=require("./scout-trace");
const path=require("node:path"),fs=require("node:fs"),crypto=require("node:crypto");
const root=path.resolve(__dirname,"../.."),rules=process.argv[2]||path.join(root,"R50-restored-clean/wechat/rules.js");
const R=require(rules);
const clone=x=>JSON.parse(JSON.stringify(x));
const sha=x=>crypto.createHash("sha256").update(x).digest("hex");
const trace=Object.freeze([{t:0,x:8,y:0},{t:.25,x:2,y:0},{t:.5,x:2,y:10},{t:.75,x:8,y:10},{t:1,x:8,y:10}].map(Object.freeze));
for(const [t,face,moving,basis] of [[0,-1,true,"trace-horizontal"],[.1,-1,true,"trace-horizontal"],[.25,-1,true,"trace-vertical"],[.49,-1,true,"trace-vertical"],[.5,1,true,"trace-horizontal"],[.9,1,false,"trace-held"],[1,1,false,"trace-held"]]){
 const h=F.traceHeading(trace,t,-1);assert.equal(h.face,face);assert.equal(h.moving,moving);assert.equal(h.basis,basis);
}
assert.equal(F.traceHeading(trace,.2,1,{x:100,y:0}),null,"wrong observed rule foot rejected");
assert.equal(F.traceHeading([{t:.5,x:1,y:1},{t:.2,x:2,y:1}],.3),null);
assert.equal(F.traceHeading([{t:0,x:1,y:1},{t:1,x:NaN,y:1}],.3),null);
const nodes=[{x:8,y:0},{x:2,y:0},{x:2,y:10},{x:8,y:10}],session={},actor={at:0,next:1,goal:2,trace};
const track=F.create();assert.deepEqual(track.lobby(session,actor,nodes),{face:-1,moving:true,basis:"edge-horizontal"});
actor.at=1;actor.next=2;assert.equal(track.lobby(session,actor,nodes).face,-1);
assert.equal(track.travel(session,actor,.6,nodes).face,1);
assert.equal(track.travel(session,actor,.3,nodes).face,-1,"earlier sample uses beat seed, not future frame");
const next={...actor,trace:[{t:0,x:8,y:10},{t:1,x:8,y:20}]};
assert.equal(track.travel(session,next,.2,nodes).face,1,"new committed beat carries last actual horizontal, even if previous last paint was earlier");
assert.equal(track.travel(session,{at:2,next:2,goal:2,trace:[]},.5,nodes).moving,false);
assert.equal(F.edgeHeading({at:1,next:1,goal:0},nodes).face,1);
assert.equal(F.edgeHeading({at:0,next:0,goal:1},nodes).face,-1);

function model(map){
 const s=R.create(map,false,{wins:0,rounds:0});assert(R.trailCalibrate(s,"novice",1234+map));R.trailLobbyInit(s);
 const l=R.mapLayout(map,2),t=F.create();let samples=0,left=0,right=0,held=0,vertical=0,returnSamples=0,pursuitSamples=0,traceMatched=0;
 // Chase begins by actual public lobby step, then pick a truly empty gate.
 for(let j=0;j<56;j++){R.trailLobbyStep(s,.08);const f=s.foyer;
  if(f?.chaser?.active){const before=JSON.stringify(s);t.lobby(s,f.chaser,l.nodes);assert.equal(JSON.stringify(s),before);}}
 const open=s.foyer.owners.findIndex(x=>!x);assert(open>=0);assert(R.trailLobbyAim(s,3+open));
 for(let j=0;j<120&&s.status==="seat";j++)R.trailLobbyStep(s,.08);
 assert.equal(s.status,"live");const quote=R.retreatQuote(s,s.player);assert(quote.allowed,quote);
 const from=s.player,destination=quote.destinations[0];assert(R.beginRetreat(s,from));assert(R.retreatAim(s,7+destination));
 const other=R.restore(clone(s));
 const actions=[];
 for(let beat=0;beat<20;beat++){
  R.second(s);R.second(other);assert.deepEqual(s,other);
  const before=JSON.stringify(s),scout=s.trail.scout;
  for(let j=0;j<=40;j++){
   const f=j/40,p=R.trailScoutPosition(s,f);if(!p)continue;
   const res=t.travel(s,scout,f,l.nodes,p);
   samples++;if(res.face<0)left++;else right++;
   if(!res.moving)held++;if(res.basis==="trace-vertical")vertical++;
   if(s.trail.travel)pursuitSamples++;else returnSamples++;
   if(res.sample){assert(Math.hypot(res.sample.x-p.x,res.sample.y-p.y)<1e-7);traceMatched++;}
   else assert.equal(res.basis,"missing-trace-held");
  }
  assert.equal(JSON.stringify(s),before,"display tracker never mutates rule state");
  actions.push({t:s.t,scout:scout.mode,at:scout.at,next:scout.next,travel:!!s.trail.travel,arrived:s.trail.lastArrivalAt});
  if(!s.trail.travel&&scout.mode==="idle")break;
 }
 assert.equal(s.player,destination);assert(!s.trail.travel);assert.equal(s.trail.scout.mode,"idle");
 assert(samples>0&&pursuitSamples>0&&traceMatched>0);
 return {map,from,destination,samples,left,right,held,vertical,returnSamples,pursuitSamples,traceMatched,actions,exactRulesUnchanged:true};
}
const models=[0,9,18].map(model);
console.log(JSON.stringify({moduleSHA:sha(fs.readFileSync(path.join(__dirname,"scout-trace.js"))),rulesSHA:sha(fs.readFileSync(rules)),synthetic:"corner/return/held/invalid/earlier/fresh-session tests pass",models},null,2));
