"""Exact Stage6 chef hurt direction wiring only; static mirror owned by A1."""
import hashlib
BASE='1518d9c41f9eac01e6410f8005646763339bb8b3855efa4bd4eb5b903c5b9fea'
def adapt_screen(s,module_source):
    if hashlib.sha256(s.encode()).hexdigest()!=BASE:raise ValueError('Wrong exact Stage6 chef direction host')
    def edit(old,new):
        nonlocal s
        if s.count(old)!=1:raise ValueError('Chef hurt anchor not unique: '+old[:100])
        s=s.replace(old,new,1)
    edit("""  if(impactLedger.receive(actor,mark,detail)){
   const foot=stagedFoot48(actor,0);""",
         """  if(impactLedger.receive(actor,mark,detail)){
   chefHurtFacing7.record(s,detail,worlds[detail.room]?.chef);
   const foot=stagedFoot48(actor,0);""")
    edit(" function cookingPose(r,roomId,age=clock){",
         """ const chefHurtFacing7=KitchenChefHurtV1.create();
 function cookingFace7(roomId,age=clock){
  if(!useLiveImpact()||age<KitchenImpactLead.CONTACT_MS||age>=KitchenImpactLead.CONTACT_MS+420||!impactGroup(roomId,'chef')?.hit)return 1;
  return chefHurtFacing7.face(s,s.t,roomId,1);
 }
 function cookingPose(r,roomId,age=clock){""")
    # Existing caller positions, sizes, pose and age are unchanged; only an
    # explicit face argument is passed to the independent static painter.
    edit("chefMotion(cookingPose(r,i),cook.x,cook.y,Math.min(76,34*z),s.record.outfit||0,'stir',s.t*1000+clock+i*170);",
         "chefMotion(cookingPose(r,i),cook.x,cook.y,Math.min(76,34*z),s.record.outfit||0,'stir',s.t*1000+clock+i*170,cookingFace7(i));")
    edit("chefMotion(cookingPose(other,i),cook.x,cook.y,68,s.record.outfit||0,'stir',s.t*1000+clock+i*170);",
         "chefMotion(cookingPose(other,i),cook.x,cook.y,68,s.record.outfit||0,'stir',s.t*1000+clock+i*170,cookingFace7(i));")
    edit("chefMotion(cookingPose(r,room),cook.x,cook.y,84,s.record.outfit||0,'stir',s.t*1000+clock+room*170);",
         "chefMotion(cookingPose(r,room),cook.x,cook.y,84,s.record.outfit||0,'stir',s.t*1000+clock+room*170,cookingFace7(room));")
    return module_source+'\n'+s
