/* Numeric source-selector audit for all19 current cats. Actual source body
 * and catArt run against a Canvas-call mock; not a pixel/phone test. */
'use strict';
const fs=require('node:fs'),A=require('node:assert/strict'),M=require('./night-motion'),path=require('node:path');
const arg=JSON.parse(fs.readFileSync(0,'utf8')),R=require(arg.rulesPath),old=require(arg.oldPresenterPath)();
const take=(a,b)=>{let i=arg.screen.indexOf(a),j=arg.screen.indexOf(b,i+a.length);A(i>=0&&j>i,a);return arg.screen.slice(i,j)};
const helpers=take(' function motionSheetReady(', ' // R50: only the existing small-body cats')+
 take(' function catFootOffset50(', ' let contactMarks=')+
 take(' function catArt(', ' function button(');
const build=new Function('images','R',`
 let calls=[],sx=1,sy=1;const phase=0;
 const g={save(){},restore(){},translate(x,y){},scale(x,y){sx=x;sy=y},drawImage(im,...a){calls.push({key:im.key,source:a.slice(0,4),rect:a.slice(4),scaleX:sx,scaleY:sy})}};
 function groundShadow(){}
 ${helpers}
 return (kind,pose,face,moving,motion)=>{calls=[];sx=sy=1;body(kind,pose,100,200,60,face,moving,motion);return calls};
 `);
const images=Object.fromEntries(Object.entries(arg.assets).map(([key,[width,height]])=>[key,{key,width,height}]));
const draw=build(images,R),rows=[];
for(let i=0;i<R.cats.length;i++){
 const kind=R.cats[i],key=R.nightSkills[i][1];
 const stationary={kind,time:3,at:3,next:3,goal:7,paw:.6,skillUntil:0,hitUntil:0};
 const skill={...stationary,paw:0,skillUntil:3.7};
 const moving={...skill,next:7};
 const poses={
  idle:{state:{...stationary,paw:0},pose:0,age:100},
  walk:{state:{...stationary,next:7,paw:0},pose:1,age:110},
  ordinary:{state:stationary,...old.appearance(stationary,true),age:100},
  skill:{state:skill,...old.appearance(skill,true),age:100},
  movingSkill:{state:moving,...M.appearance(moving,key,old.appearance(moving,true)),age:110},
  hit:{state:{...moving,hitUntil:3.2},...old.appearance({...moving,hitUntil:3.2},true),age:100}
 };
 const cells={};
 for(const [tag,v] of Object.entries(poses)){
  const left=draw(kind,v.pose,-1,v.state.at!==v.state.next,{age:v.age,actionAge:v.actionAge,hitAge:tag==='hit'?100:undefined});
  const right=draw(kind,v.pose,1,v.state.at!==v.state.next,{age:v.age,actionAge:v.actionAge,hitAge:tag==='hit'?100:undefined});
  A.equal(left.length,1);A.equal(right.length,1);A.deepEqual(left[0].source,right[0].source);A.equal(left[0].key,right[0].key);
  const native=kind==='灵巧猫'&&v.pose===2?-1:1;
  A.equal(Math.sign(left[0].scaleX),-native);A.equal(Math.sign(right[0].scaleX),native);
  const [x,y,w,h]=left[0].source,im=images[left[0].key];A(x>=0&&y>=0&&x+w<=im.width&&y+h<=im.height);
  cells[tag]={pose:v.pose,atlas:left[0].key,source:left[0].source,leftScaleSign:Math.sign(left[0].scaleX),rightScaleSign:Math.sign(right[0].scaleX)};
 }
 if(kind==='橘猫'){A.equal(cells.walk.atlas,'catMotion41');A.equal(cells.ordinary.atlas,'catMotion41');A.equal(cells.ordinary.source[1],192);}
 else A.equal(cells.ordinary.pose,0);
 A.equal(cells.movingSkill.pose,key==='dash'?2:1);
 rows.push({kind,skillKey:key,cells});
}
A.equal(rows.length,19);
console.log(JSON.stringify({scope:'Actual Stage4 source selector and mirror signs in numeric mock. Atlas header sizes only. Not anatomical paw/direction or browser art verification.',rows},null,2));
