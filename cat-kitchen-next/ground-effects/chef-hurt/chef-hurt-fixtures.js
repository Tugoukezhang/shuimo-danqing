/* Controlled legal dense arrival fixtures; state after commit always real rules.
 * No natural simultaneous arrival claim. */
'use strict';
const fs=require('node:fs'),Module=require('node:module'),path=require('node:path'),A=require('node:assert/strict');
const file=path.resolve(process.argv[2]),m=new Module(file,module);m.filename=file;m.paths=Module._nodeModulePaths(path.dirname(file));m._compile(fs.readFileSync(0,'utf8'),file);const R=m.exports;
const cp=x=>JSON.parse(JSON.stringify(x));
function make(mode,room){
 const s=R.create(18,false,{wins:0,rounds:0,muted:true});R.seat(s,room);s.workshop=true;s.sceneUIVersion=42;
 s.rooms.forEach((r,i)=>{r.worldRoom=i;r.worldMap=s.map;r.layoutVersion=s.layoutVersion||1;});
 if(mode==='mixed12')A(R.build(s,room,0,'aegis'));
 for(let j=0;j<30;j++)R.second(s);
 const lead=s.cats.find(c=>c.room===room);A(lead&&lead.kind==='橘猫');A.equal(s.status,'live');
 const actor=(kind='橘猫',inside=true)=>({...cp(lead),kind,inside,walk:0,stun:0,dig:0,immune:0,delay:0,entryStep:0});
 s.cats=mode==='mixed12'?[...Array.from({length:6},()=>actor('橘猫',false)),...Array.from({length:2},()=>actor('长舌猫',false)),...Array.from({length:4},()=>actor())]:Array.from({length:6},()=>actor());
 if(mode==='shield6')A(R.action(s,room,'shield'));
 if(mode==='terminal6'){R.second(s);A.equal(s.rooms[room].hp,11);A.equal(s.status,'live');}
 const initial=R.restore(cp(s)),after=R.restore(cp(initial)),receipts=[],lookup=new Map(after.cats.map((c,i)=>[c,i]));
 function cb(){}
 cb.contactResultMeta=(actor,mark,d)=>receipts.push({actor:lookup.get(actor),...d});
 R.second(after,cb);
 const chef=R.mapLayout(s.map,s.layoutVersion||1).worlds[room].chef;
 const hits=receipts.filter(v=>v.actualTarget==='chef'&&v.appliedDamage>0);
 const dirs=hits.map(v=>Math.sign(v.worldPoint.x-chef.x));
 A(dirs.every(x=>x===(room%2?-1:1)));
 if(mode==='terminal6'){A.equal(after.status,'lost');A.equal(after.rooms[room].hp,0);A(hits.some(v=>v.fatalChef));}
 else if(mode==='shield6'){A.equal(after.rooms[room].hp,65);A.equal(hits.length,0);}
 else{A.equal(after.status,'live');A.equal(after.rooms[room].hp,11);A.equal(hits.length,6);}
 return {mode,room,initial,after,receipts,chef,hits:dirs.length,expectedFace:dirs[0]||1,controlled:true};
}
console.log(JSON.stringify([make('chef6',1),make('mixed12',1),make('chef6',0),make('shield6',1),make('terminal6',1)]));
