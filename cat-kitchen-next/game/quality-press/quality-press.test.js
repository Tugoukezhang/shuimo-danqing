'use strict';
const A=require('node:assert/strict'),M=require('./quality-press');
for(const original of [1,1.2,2,2.5,3,4]){A.equal(M.backingRatio(original,'high'),original);A.equal(M.backingRatio(original,'garbage'),original);A.equal(M.backingRatio(original,'low'),Math.min(original,1.25));}
let val=null;const pref=()=>M.preference(()=>val,v=>val=v),one=pref();
A.equal(one.get(),'high');A.equal(one.set('low'),'low');A.equal(pref().get(),'low');A.equal(pref().set('high'),'high');A.equal(pref().get(),'high');
const noStorage=M.preference(()=>{throw Error('read')},()=>{throw Error('write')});A.equal(noStorage.get(),'high');A.equal(noStorage.persisted(),false);A.equal(noStorage.set('low'),'low');A.equal(noStorage.persisted(),false);
const card={x:10,y:20,w:110,h:87},owner={},context=()=> 'actual card';const g={x:20,y:30,lastX:20,lastY:30,dragged:false,page:'wardrobe',press:{target:card,session:owner,context:'actual card'}};
const held=(p=g,rect=card,disabled=false,session=owner,ctx=context)=>M.held(rect,p,'wardrobe',0,disabled,session,ctx);
A(held());A(!held(null));A(!held({...g,dragged:true}));A(!held({...g,lastX:8}));A(!held({...g,page:'book'}));A(!held(g,card,true));A(!held(g,card,false,{}));A(!held(g,card,false,owner,()=> 'changed'));A(!held({...g,press:null}));
A(!held(g,{x:0,y:0,w:360,h:640}));A(!held(g,{x:11,y:21,w:109,h:86},true));
A(held({...g,press:{...g.press,target:{x:9,y:19,w:112,h:89}}}),'existing larger actual target may contain visual');
A(!held({...g,lastX:120}),'half-open boundary');
console.log('PASS default original ratio, explicit capped quality preference/reload/storage failure, captured context and hold/drift/cancel');
