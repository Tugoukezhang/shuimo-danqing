/* Existing stage bounds: prioritize visible disjoint edge controls; no world
 * hit expansion and no claim that a 54/62-logical header can reach 44 CSS
 * high on every safe-area device. */
const KitchenDefenseHeader10=(()=>{
 const rect=(x,y,w,h)=>Object.freeze({x,y,w,h});
 const workshop=Object.freeze({
  title:rect(6,0,108,30),time:rect(116,0,52,30),
  door:rect(4,30,80,32),chef:rect(86,30,80,32),finance:rect(169,0,64,62),
  map:rect(235,0,58,62),pause:rect(296,0,64,62)
 });
 const district=Object.freeze({home:rect(239,0,54,54),pause:rect(296,0,64,54)});
 return Object.freeze({workshop,district});
})();
if(typeof module!=='undefined')module.exports=KitchenDefenseHeader10;
