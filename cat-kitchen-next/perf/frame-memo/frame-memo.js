/* Exact, presentation-only reuse within one synchronous world paint.
 * No cross-frame, rule-tick, camera, or actor-state reuse. */
const KitchenRenderMemoV1=(()=>{
 'use strict';
 function create(){
  let feet=null,sizes=null;
  function begin(){feet=new Map();sizes=new Map();}
  function end(){feet=null;sizes=null;}
  function foot(actor,f,raw){
   if(!feet)return raw(actor,f);
   let values=feet.get(actor);
   if(!values){values=new Map();feet.set(actor,values);}
   if(values.has(f))return values.get(f);
   const value=raw(actor,f);values.set(f,value);return value;
  }
  function size(actor,project,raw){
   if(!sizes)return raw(actor,project);
   let values=sizes.get(project);
   if(!values){values=new Map();sizes.set(project,values);}
   if(values.has(actor))return values.get(actor);
   const value=raw(actor,project);values.set(actor,value);return value;
  }
  return Object.freeze({begin,end,foot,size,active:()=>feet!==null});
 }
 return Object.freeze({create});
})();
if(typeof module==='object'&&module.exports)module.exports=KitchenRenderMemoV1;
