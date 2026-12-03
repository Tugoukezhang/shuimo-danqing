'use strict';const assert=require('node:assert/strict'),P=require('./chapter-presenter.js');
const defs=[['time',60,60],['harvest',40,25],['ice',45,2],['aid',50,2],['food',65,120],['escort',85,1],['vent',60,2],['net',40,1],['turret',75,3],['feast',120,80]].map(([task,min,target])=>({task,min,target,name:task}));
const s={status:'live',t:39,player:0,chapterRun:{id:1},rooms:[{hp:65},{hp:60},{hp:65},{hp:65}],escort:false};
const old=JSON.stringify(s);assert.match(P.progress(s,defs[1],25),/苗床收成 25\/25.*当前达标，再守1秒/);assert.match(P.progress(s,defs[1],0),/至少再守1秒/);assert.equal(JSON.stringify(s),old);
for(const d of defs){const live={...s,t:d.min-1,escort:['escort','feast'].includes(d.task)};const text=P.progress(live,d,d.target);assert.match(text,d.task==='time'?/59\/60秒/:/再守1秒/);const win=P.result({...live,t:d.min,status:'won'},d,d.target);assert.equal(win.title,'章节完成');assert.match(win.reason,new RegExp('守满'+d.min+'秒'));}
assert.match(P.progress({...s,t:50},defs[1],0),/截止剩70秒/);
const loss={...s,t:120,status:'lost'};assert.equal(P.result(loss,defs[1],0).title,'章节目标未达');assert.match(P.result(loss,defs[1],0).reason,/已到120秒/);
assert.equal(P.result({...loss,t:50,rooms:[{hp:0},{hp:65}]},defs[1],25).title,'己灶失守');
assert.equal(P.result({...loss,escort:true,rooms:[{hp:65},{hp:0}]},defs[5],0).title,'护邻失守');
assert.equal(P.result({...loss,escort:true,rooms:[{hp:0},{hp:0}]},defs[5],0).title,'两灶失守');
assert.equal(P.result({...loss,t:77},defs[1],25).title,'章节未完成');assert.equal(P.result({...loss,chapterRun:null},defs[1],0),null);assert.equal(P.progress({...s,status:'seat'},defs[1],0),'');
console.log('PASS: ten chapter metric phrases, true minimum timing, terminal categories, old ambiguity, no state mutation. Escort loss examples here are controlled presentation fixtures.');
