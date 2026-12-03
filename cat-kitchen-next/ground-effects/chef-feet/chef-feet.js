// Stage7: anchor existing chef portrait crops to their original alpha support.
// Measurements refer to the alpha>=32 exclusive bottom, not anatomical soles.
// Simulation feet, art size, source rectangle, animation and hit geometry stay put.
const KitchenChefFeet=(()=>{
 const actorBottom=Object.freeze([220,218,219,219]),legacy=.93;
 const dimensions=(image,w,h)=>image?.width===w&&image?.height===h;
 function anchor(images,pose,outfit){
  if(!Number.isInteger(pose)||pose<0||pose>3)return legacy;
  // Match chefArt's actual precedence, including partial/invalid resources.
  // A selected-but-unrecognized atlas is never mistaken for another atlas.
  if(outfit>=9&&outfit<=12&&images.finalGarments?.width)
   return dimensions(images.finalGarments,768,768)?187/192:legacy;
  if(outfit>=1&&outfit<=8&&images.garments?.width)
   return dimensions(images.garments,768,1536)?187/192:legacy;
  if(images.actors?.width)return dimensions(images.actors,880,880)?actorBottom[pose]/220:legacy;
  // Legacy JPEG icon/fallback shapes have no validated alpha support.
  return legacy;
 }
 function paint(context,images,pose,x,foot,size,outfit,face,draw){
  const y=-size*anchor(images,pose,outfit);
  // A real caller supplies -1 for leftward motion/actual directional effect.
  // Default-facing static art remains unreflected, preserving prior convention.
  if(face!==-1)return draw(x-size/2,foot+y,size);
  context.save();
  try{
   context.translate(x,foot);context.scale(-1,1);
   return draw(-size/2,y,size);
  }finally{context.restore();}
 }
 return Object.freeze({anchor,paint});
})();
