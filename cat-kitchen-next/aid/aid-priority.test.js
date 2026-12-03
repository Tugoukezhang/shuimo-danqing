'use strict';
const test = require('node:test');
const A = require('node:assert/strict');
const { choose } = require('./aid-priority');

const make = (slots, wallet=30, price=27, basicType='basic') => {
  const calls=[];
  const frozen=Object.freeze(slots.map(v => v && Object.freeze({...v})));
  const before=JSON.stringify(frozen);
  const result=choose({slots:frozen,basicType,wallet,quote:(j,t)=>{
    calls.push([j,t]); return price;
  }});
  A.equal(JSON.stringify(frozen),before);
  return {result,calls};
};
test('aid in first slot does not change where missing basic defence is built',()=>{
  const {result,calls}=make([{type:'production',level:1},null,null],30);
  A.deepEqual(result,{action:'build',slot:1,type:'basic',price:27});
  A.deepEqual(calls,[[1,'basic']]);
});
test('ordinary empty room resolves original first position',()=>{
  A.deepEqual(make([null,null]).result,{action:'build',slot:0,type:'basic',price:27});
});
test('already present basic defence delegates without quoting or spending',()=>{
  A.deepEqual(make([null,{type:'basic',level:2},null]),{result:{action:'delegate'},calls:[]});
});
test('full inventory delegates without overwriting aid gifts',()=>{
  A.deepEqual(make([{type:'production',level:1},{type:'utility',level:1}]),{result:{action:'delegate'},calls:[]});
});
test('insufficient helper funds defer exactly, do not substitute cheaper equipment',()=>{
  A.deepEqual(make([{type:'utility',level:1},null],26).result,
    {action:'defer',reason:'funds',slot:1,type:'basic',price:27,shortfall:1});
});
test('exact funds and host discount honor real quote',()=>{
  A.deepEqual(make([null],19,19).result,{action:'build',slot:0,type:'basic',price:19});
});
test('the host supplies primary type: no embedded facility names',()=>{
  A.deepEqual(make([{type:'production',level:1},null],40,31,'custom').result,
    {action:'build',slot:1,type:'custom',price:31});
});
test('invalid quote or wallet cannot produce a construction intent',()=>{
  for(const price of [0,-1,1.5,NaN,Infinity]) A.equal(make([null],30,price).result.action,'defer');
  A.equal(make([null],NaN).result.action,'defer');
});
test('malformed request is explicit',()=>{
  A.throws(()=>choose({slots:null,basicType:'x',wallet:30,quote:()=>27}),TypeError);
});
