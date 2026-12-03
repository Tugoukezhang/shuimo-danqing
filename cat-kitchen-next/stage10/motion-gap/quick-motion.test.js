'use strict';
const A=require('node:assert/strict'),Q=require('./quick-motion');
const kinds=['橘猫','掘地猫','长舌猫','灵巧猫','锅盖猫','蒸汽猫','擀面猫','口袋猫','海绵猫','糖浆猫','拨钟猫','熄火猫','尝汤猫','穿堂猫','焖锅猫','纸鸢猫','米袋猫','回声猫','雪团猫'];
let tested=0;
for(const kind of kinds)for(const rulePose of [0,1,2,3])for(const drawPose of [0,1,2,3])for(const age of [-1,0,16,119,120,220,479,480,512]){
 const raid={kind,pose:rulePose},same=JSON.stringify(raid);
 const old=kind==='橘猫'&&(rulePose===1||rulePose===2)&&drawPose!==3&&age>=0&&age<480;
 A.equal(Q.ordinarySheet(raid,drawPose,age),old&&rulePose===1);A.equal(JSON.stringify(raid),same);tested++;
}
A.equal(Q.ordinarySheet({kind:'橘猫',pose:1},1,NaN),false);A.equal(Q.ordinarySheet({kind:'橘猫',pose:1},1,Infinity),false);
console.log('PASS:',tested,'selector states; only pose2 ordinary-row substitution removed, hurt/timing/other cats unchanged');
