'use strict';
const A=require('node:assert/strict'),K=require('./kill-feedback.js');
const actor={hp:-1},alive={hp:20},state={status:'live',t:32,cats:[alive]};
const receipt={t:32,index:0,room:0,shotKilled:true,actorDeadAfterRevive:true,
 hpAfterRevive:-1,hpAfterPassive:4,committedProjectileDamage:4,revived:false,miss:false,actualFireSlots:[1,3]};
const set=(d=receipt)=>[1,3].map((slot,i)=>({actor,receipt:d,room:d.room,actualSource:true,slot,miss:d.miss,
 at:1075+i*55,duration:230,target:{x:145,y:218}}));
let f=set();A.equal(K.confirm(f,state,[{actor,detail:receipt}]),1);A.equal(f[0].killCue,undefined);A.equal(f[1].killCue,true);
A.equal(K.confirm(f,state,[{actor,detail:receipt}]),0);A.equal(f.filter(x=>x.killCue).length,1);
const end=1360;A(!K.active(f[1],end-.01));A(K.active(f[1],end));A(K.active(f[1],end+259.999));A(!K.active(f[1],end+260));
A(!K.active(f[0],end));A(K.active(f[1],end+50));A(K.active(f[1],end+50)); // paused unchanged clock
let paints=[],stack=[],ctx={globalAlpha:1,strokeStyle:'none',lineWidth:7,lineCap:'butt',save(){stack.push([this.globalAlpha,this.strokeStyle,this.lineWidth,this.lineCap]);},restore(){[this.globalAlpha,this.strokeStyle,this.lineWidth,this.lineCap]=stack.pop();},beginPath(){},ellipse(...args){this.path=args},stroke(){paints.push({path:this.path,alpha:this.globalAlpha,width:this.lineWidth,color:this.strokeStyle});}};
A(K.paint(ctx,f[1],end,123,222,80));A(K.paint(ctx,f[1],end+130,123,222,80));A(!K.paint(ctx,f[1],end+260,123,222,80));
A.equal(paints.length,2);A.deepEqual(paints[0].path.slice(0,4),[123,222,12,4.5600000000000005]);A.equal(paints[0].alpha,.58);A.equal(paints[1].alpha,.145);A(paints[1].path[2]<12);A.equal(ctx.globalAlpha,1);A.equal(ctx.strokeStyle,'none');A.equal(ctx.lineWidth,7);
for(const alter of [{shotKilled:false},{actorDeadAfterRevive:false},{hpAfterPassive:0},{hpAfterRevive:1},{committedProjectileDamage:0},{revived:true},{miss:true},{t:31},{actualFireSlots:null},{actualFireSlots:[]},{actualFireSlots:[1,3,3]}]){
 const d={...receipt,...alter};f=set(d);A.equal(K.confirm(f,state,[{actor,detail:d}]),0,JSON.stringify(alter));A(f.every(x=>!x.killCue));
}
for(const altered of [{...state,status:'won'},{...state,status:'lost'},{...state,cats:[actor]}]){
 f=set();A.equal(K.confirm(f,altered,[{actor,detail:receipt}]),0);A(f.every(x=>!x.killCue));
}
for(const alter of [g=>g.pop(),g=>g[0].actualSource=false,g=>g[0].room=3,g=>g[0].target.x=NaN,g=>g[0].at=Infinity,g=>g[0].receipt={...receipt},g=>g[1].slot=1]){
 f=set();alter(f);A.equal(K.confirm(f,state,[{actor,detail:receipt}]),0);A(f.every(x=>!x.killCue));
}
f=set();f[1].at=f[0].at;A.equal(K.confirm(f.reverse(),state,[{actor,detail:receipt}]),1);A(f.find(x=>x.slot===1).killCue);
f.length=0;A.equal(K.confirm(f,state,[{actor,detail:receipt}]),0); // exit/reload/flight-cap removal
console.log('PASS: multi-source latest/tie, one actual dead actor, causal rejection, active time/pause, shape/alpha and context restore, queue lifecycle');
