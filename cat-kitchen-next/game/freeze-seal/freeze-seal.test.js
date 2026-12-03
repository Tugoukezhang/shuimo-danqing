'use strict';
const test=require('node:test'),A=require('node:assert/strict'),P=require('./freeze-seal');
test('actual positive full supply; partial and empty are not full',()=>{A(P.fullSupply({made:3,need:2,ice:2}));A(!P.fullSupply({made:1,need:2,ice:1}));A(!P.fullSupply({made:3,need:0,ice:0}));});
test('new focused full dispatch allows a surviving split target',()=>{A(P.qualifies({hp:26,iceOnTarget:1,totalIce:2,fullAtDispatch:true}));});
test('legacy comparison unchanged, even while room is full but targets split',()=>{A(!P.qualifies({hp:26,iceOnTarget:1,totalIce:2,fullAtDispatch:null}));A(P.qualifies({hp:26,iceOnTarget:2,totalIce:2}));});
test('underpowered allocation can never gain late credit when door/supply changes',()=>{A(!P.qualifies({hp:26,iceOnTarget:1,totalIce:2,fullAtDispatch:false}));});
test('destroyed target or no actual assigned ice is ineligible in new focused mode',()=>{A(!P.qualifies({hp:0,iceOnTarget:1,totalIce:2,fullAtDispatch:true}));A(!P.qualifies({hp:4,iceOnTarget:0,totalIce:2,fullAtDispatch:true}));});
test('safe descriptions state existing cap, single-unit threshold and no Lv6 gain',()=>{A.equal(P.safeText(4),'每次最多保护 8 食材');A.match(P.safeText(5),/上限 8.*单台5级/);A.match(P.safeText(6),/上限 8.*6级不增防盗/);A(!/12/.test(P.safeText(6)));});
test('old and new focused text accurately distinguishes split credit',()=>{A.match(P.dynamoText(1,true,true),/每个存活来客返 2/);A.match(P.dynamoText(1,true,false),/旧局.*全投单猫/);});
