// Pure helper invariants. Does not use a browser or alter an actual save.
'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const I=vm.runInNewContext(fs.readFileSync(path.join(__dirname,'input-guard.js'),'utf8')+'\ninputGuardStage3');
const session={},ctx='[page,drawer,slot,category,shelf]';
const button=(x=10,y=20,w=44,h=44)=>({x,y,w,h,fn:()=>true});
const b=button(),next=button();
assert.equal(I.pick([b],9,30),undefined);
assert.equal(I.pick([b],9,30,true),b); // world-only existing near-edge tolerance
assert.equal(I.pick([b],10,20),b);
assert.equal(I.pick([b],54,30),undefined);
assert.equal(I.capture([b],9,30,session,ctx),null);
const p=I.capture([b],30,40,session,ctx);
assert.equal(I.matches(p,[next],30,40,session,ctx),true);
assert.equal(I.matches(p,[button(10.4)],30,40,session,ctx),true);
assert.equal(I.matches(p,[button(11)],30,40,session,ctx),false);
assert.equal(I.matches(p,[next],30,40,session,'changed category'),false);
assert.equal(I.matches(p,[next],30,40,{},ctx),false);
assert.equal(I.matches(p,[{...next,fn:()=>false}],30,40,session,ctx),false);
assert.equal(I.matches(p,[],30,40,session,ctx),false);
assert.equal(I.matches(p,[button(),button(54)],55,40,session,ctx),false);
assert.equal(I.matches(p,[next],55,40,session,ctx),false);
const hit={...b,hit:(x,y)=>x===30&&y===40};
assert.equal(I.pick([hit],31,40,true),undefined);
assert.equal(I.pick([hit],30,40),hit);
console.log('16 assertions pass: exact rectangle/custom hit, world-only tolerance, stable repaint, subpixel tolerance, drift, context, state, callback, consumed table, neighbouring action');
