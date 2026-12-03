/* Controlled density models, from actual Rules.create/seat/build/tick.
 * No claim that the cloned simultaneous arrivals occurred naturally. */
'use strict';
const fs=require('node:fs'),Module=require('node:module'),path=require('node:path'),assert=require('node:assert/strict');
const filename=path.resolve(process.argv[2]);
const m=new Module(filename,module);m.filename=filename;m.paths=Module._nodeModulePaths(path.dirname(filename));m._compile(fs.readFileSync(0,'utf8'),filename);const R=m.exports;
const clone=x=>JSON.parse(JSON.stringify(x));
function fixture(mode) {
 const s=R.create(18,false,{wins:0,rounds:0,muted:true});R.seat(s,0);s.workshop=true;s.sceneUIVersion=42;
 s.rooms.forEach((r,i)=>{r.worldRoom=i;r.worldMap=s.map;r.layoutVersion=s.layoutVersion||1;});
 if(mode!=='door6')assert(R.build(s,0,0,'aegis'));
 for(let i=0;i<30;i++)R.second(s);
 const lead=s.cats.find(c=>c.room===0);assert(lead&&lead.kind==='橘猫',lead);assert(s.t===30&&s.status==='live');
 const make=(kind='橘猫',inside=false)=>({...clone(lead),kind,inside,walk:0,stun:0,dig:0,immune:0,delay:0,entryStep:0});
 s.cats=mode==='door6'?Array.from({length:6},()=>make()):
  [...Array.from({length:6},()=>make()),...Array.from({length:2},()=>make('长舌猫')),...Array.from({length:4},()=>make('橘猫',true))];
 const own=s.rooms[0];assert.equal(own.door,90);assert.equal(own.hp,65);
 if(mode!=='door6')assert.equal(own.barrier,12);
 if(mode==='shield12')assert(R.action(s,0,'shield'));
 // restore independently, ensuring the controlled state is accepted.
 const before=R.restore(clone(s));assert(before.status==='live'&&before.player===0);
 const after=R.restore(clone(before)),events=[],lookup=new Map(after.cats.map((a,i)=>[a,i]));
 function cb(){}
 cb.contactResultMeta=(a,mark,d)=>events.push({actor:lookup.get(a),...d});
 R.second(after,cb);
 assert.equal(after.status,'live');
 assert.equal(after.t,31);
 assert.equal(after.contacts.length,before.cats.length);
 const expected={door6:[18,65,0],mixed12:[30,11,0],shield12:[90,65,12]}[mode];
 assert.deepEqual([after.rooms[0].door,after.rooms[0].hp,after.rooms[0].barrier||0],expected);
 return {mode,initial:before,after,events,expected,controlled:true,template:{kind:lead.kind,hp:lead.hp,spawnAt:lead.spawnAt,walk:lead.walk},build:mode!=='door6'?'genuine aegis build and 30 beats of reserve accumulation':'no defense device'};
}
console.log(JSON.stringify(['door6','mixed12','shield12'].map(fixture)));
