'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const A=vm.runInNewContext(fs.readFileSync(path.join(__dirname,'chef-feet.js'),'utf8')+'\nKitchenChefFeet');
const images={actors:{width:880,height:880},garments:{width:768,height:1536},finalGarments:{width:768,height:768}};
function approx(x,y){assert.ok(Math.abs(x-y)<1e-9,[x,y]);}
function mock(){
 let sign=1,tx=0,ty=0,depth=0,save=[];
 return {save(){save.push([sign,tx,ty]);depth++},restore(){[sign,tx,ty]=save.pop();depth--},translate(x,y){tx+=sign*x;ty+=y},scale(x,y){assert.equal(y,1);sign*=x},transform(x,y){return [tx+sign*x,ty+y]},get depth(){return depth}};
}
let count=0;
for(let outfit=0;outfit<13;outfit++)for(let pose=0;pose<4;pose++)for(const face of [1,-1])for(const size of [31,64,84]){
 const g=mock(),foot=[177.25,263.875],ay=outfit?187/192:[220,218,219,219][pose]/220;
 approx(A.anchor(images,pose,outfit),ay);
 let n=0;
 A.paint(g,images,pose,...foot,size,outfit,face,(x,y,s)=>{n++;assert.equal(s,size);const a=g.transform(x,y),b=g.transform(x+s,y+s);
  approx((a[0]+b[0])/2,foot[0]);approx(a[1]+size*ay,foot[1]);approx(b[0]-a[0],face*size);
 });
 assert.equal(n,1);assert.equal(g.depth,0);count++;
}
assert.equal(A.anchor({actors:images.actors},2,12),219/220);
assert.equal(A.anchor({...images,garments:{width:1,height:2}},1,3),.93);
assert.equal(A.anchor({...images,finalGarments:{width:768,height:700}},1,11),.93);
assert.equal(A.anchor({},1,0),.93);
assert.equal(A.anchor(images,9,0),.93);
const g=mock();
assert.throws(()=>A.paint(g,images,1,3,4,21,4,-1,()=>{throw Error('art draw')}),/art draw/);
assert.equal(g.depth,0);
console.log(count+' portrait placements (13×4×2 faces×3 sides) with unchanged size/foot; partial/unknown atlas, invalid pose and restore tests pass');
