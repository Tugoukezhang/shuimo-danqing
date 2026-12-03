/* Presentation-only chapter status. The actual Rules.campaign and
 * Rules.missionValue remain the sole objective definitions and adjudication. */
const KitchenChapterPresenter=(()=>{
 const N=(v,f=0)=>Number.isFinite(v)?Math.max(0,v):f;
 const ally=s=>s.rooms?.[(s.player+1)%4];
 function metric(s,d,value){
  const n=N(value),target=N(d.target),pair=n+'/'+target;
  switch(d.task){
   case 'time':return '守时 '+N(s.t)+'/'+N(d.min)+'秒';
   case 'harvest':return '苗床收成 '+pair;
   case 'ice':return '供电冰喷 '+pair+'级';
   case 'aid':return '援建新设施 '+pair;
   case 'food':return '己灶库存 '+pair;
   case 'escort':return '护邻 '+N(ally(s)?.hp)+'/65';
   case 'vent':return '风轮＋击退 '+pair;
   case 'net':return '兜网打断 '+pair;
   case 'turret':return '单座喷水器 '+pair+'级';
   case 'feast':return '护邻 '+N(ally(s)?.hp)+'/65 · 粮 '+pair;
   default:return '任务进度 '+pair;
  }
 }
 function progress(s,d,value){
  if(!s?.chapterRun||!d||s.status!=='live'||s.player<0)return '';
  const text=metric(s,d,value),left=Math.max(0,N(d.min)-N(s.t)),deadline=Math.max(0,120-N(s.t));
  // Current-resource/device conditions can be lost again; never promise
  // a finished chapter until the authoritative terminal result says won.
  if(d.task==='time')return text;
  if(d.task==='escort'||d.task==='feast')return text+(left?' · 再守'+left+'秒':' · 截止剩'+deadline+'秒');
  return text+(left?(N(value)>=d.target?' · 当前达标，再守'+left+'秒':' · 至少再守'+left+'秒'):' · 截止剩'+deadline+'秒');
 }
 function result(s,d,value){
  if(!s?.chapterRun||!d||!['won','lost'].includes(s.status)||s.player<0)return null;
  const text=metric(s,d,value),own=s.rooms?.[s.player],neighbor=s.escort?ally(s):null,ownLost=Number.isFinite(own?.hp)&&own.hp<=0,allyLost=Number.isFinite(neighbor?.hp)&&neighbor.hp<=0;
  if(s.status==='won')return {title:'章节完成',reason:text+' · 守满'+N(d.min)+'秒',summary:d.name+' · 通关条件达成'};
  if(ownLost||allyLost){const title=ownLost&&allyLost?'两灶失守':ownLost?'己灶失守':'护邻失守';return {title,reason:ownLost&&allyLost?'己厨与护邻耐久耗尽':ownLost?'己厨耐久耗尽':'受护邻厨耐久耗尽',summary:d.name+' · '+text};}
  // Old saves did not record a reason enum. Infer a deadline loss only from
  // valid terminal facts; an ambiguous/legacy state stays explicitly unknown.
  if(s.t>=120&&Number.isFinite(value)&&value<d.target)return {title:'章节目标未达',reason:text+' · 已到120秒',summary:d.name+' · 存活但任务未达'};
  return {title:'章节未完成',reason:'通关条件未全部满足',summary:d.name+' · '+text};
 }
 return Object.freeze({metric,progress,result});
})();
if(typeof module==='object'&&module.exports)module.exports=KitchenChapterPresenter;
