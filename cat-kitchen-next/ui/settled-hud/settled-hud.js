/* Settled defense HUD: only committed result state, no live action or forecast. */
const KitchenSettledHud=(()=>{
  function summary(page,state,travelling=false){
    if(page!=='ending'||!state||!['won','lost'].includes(state.status))return null;
    const t=Number.isFinite(state.t)?Math.max(0,state.t):0;
    const r=state.rooms?.[state.player], move=state.trail?.travel;
    let detail='';
    if(travelling&&Number.isFinite(move?.hp))detail='迁灶主厨 '+move.hp+'/65';
    else if(Number.isFinite(r?.door)&&Number.isFinite(r?.hp))detail='房门 '+r.door+'/90 · 主厨 '+r.hp+'/65';
    return Object.freeze({title:state.status==='won'?'守灶成功':'厨房失守',elapsed:t+'秒',detail,
      footer:'本局结束 · 无需继续操作',record:state.credited?'已结算':'本局结束'});
  }
  return Object.freeze({summary});
})();
if(typeof module==='object'&&module.exports)module.exports=KitchenSettledHud;
