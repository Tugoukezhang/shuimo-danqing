/* The DOM owns hit testing and focus. All coordinates for drawing and controls share one transform. */
(()=>{
'use strict';
const P=Pantry,U=HearthSurface,{clamp}=P,doc=document,main=doc.querySelector('main'),base=doc.querySelector('#floor'),
canvas=doc.querySelector('#paint'),g=canvas.getContext('2d'),under=base.getContext('2d'),layer=doc.querySelector('#targets'),voice=doc.querySelector('#voice');
const cream='#fff2d7',dark='#173c34',gold='#ffcd73',soft='#e8d3aa',ink='#493220',brick='#913b22';
let H=640,scale=1,D=1,oldFloor='',dirty=true,clock=0,last=0,bank=0,posted=0;
let page='home',modal='',backPage='',section=0,pn=0,slot=0,roomNo=0,choice=0,record=0,speed=1;
let buttons=[],pressed=null,revision=0,stored=true,thread=0,tip='',expiry=0,activeAudio=null;
let state={schema:2,unlocked:0,marks:0,badges:[],wins:0,rounds:0,snacks:0,look:0,mute:false,camp:null,lastDay:'',recipe:0,bonus:0,
  config:{map:0,diff:0,level:-1,mode:0,avatar:0,ally:0,talent:0},run:null,result:null};
const savekey='lantern.portable.v2';
function valid(v){
 if(!v||v.schema!==2||!v.config||!Array.isArray(v.badges)||!Number.isInteger(v.look)||!P.outfits[v.look])return false;
 const r=v.run;
 if(!r)return true;
 return r.version===1&&Number.isInteger(r.t)&&r.t%20===0&&r.t>=0&&Number.isInteger(r.home)&&r.home>=0&&r.home<4&&P.maps[r.map]&&
  r.squad?.length===4&&r.squad.every(a=>a?.tiles?.length===8&&a.tiles.every(m=>!m||P.menu[m.id]&&m.l>0&&m.l<=P.menu[m.id].cap)&&
   [a.fx,a.cats,a.shots].every(Array.isArray)&&Number.isFinite(a.hp+a.door))
}
function digest(text){let v=2166136261;for(let i=0;i<text.length;i++)v=Math.imul(v^text.charCodeAt(i),16777619);return v>>>0}
function notify(text,ms=2050){voice.textContent=tip=text;expiry=performance.now()+ms;dirty=true}
function restore(){
 try{
  let damaged=false;
  for(let i=0;i<2;i++){
   const line=localStorage.getItem(savekey+i);if(!line)continue;
   try{
    const {n,body,check}=JSON.parse(line),v=JSON.parse(body);
    if(!valid(v)||check!==digest(body)||!Number.isSafeInteger(n))throw Error();
    if(n>thread){thread=n;state=v}
   }catch(_){damaged=true}
  }
  if(damaged)notify(thread?'已从另一份本机记录恢复':'存档异常 · 新一局将在本机重新记录',4000)
 }catch(_){stored=false}
}
function save(){
 try{
  const n=thread+1,body=JSON.stringify(state);localStorage.setItem(savekey+n%2,JSON.stringify({n,body,check:digest(body)}));
  thread=n;stored=true
 }catch(_){if(stored)notify('无法写入存档 · 退出前请留意',3200);stored=false}
}
restore();let s=state.run,cfg=state.config;
if(state.result)page='result';
const keys={tap:[450,585],place:[365,545,720],water:[890,510],break:[147,99],freeze:[796,1194],eat:[638,810],fail:[328,246,196],win:[392,523,659,784,1047]};
function hush(){
 if(!activeAudio)return;
 for(const n of activeAudio.playing){try{n.stop()}catch(_){}}
 activeAudio.playing.clear()
}
function unlock(){
 if(state.mute||doc.hidden)return;
 try{
  const Type=window.AudioContext||window.webkitAudioContext;if(!Type)return;
  if(!activeAudio)activeAudio={ctx:new Type(),playing:new Set(),last:-10};
  if(activeAudio.ctx.state==='suspended')activeAudio.ctx.resume().catch(()=>{})
 }catch(_){}
}
function play(name){
 if(state.mute||!activeAudio||doc.hidden||modal==='pause')return;
 const a=activeAudio,t=a.ctx.currentTime;if(t-a.last<.075&&['water','break','freeze'].includes(name))return;
 if(a.playing.size>=12)return;
 const ctx=a.ctx;a.last=t;
 (keys[name]||keys.tap).forEach((f,i)=>{
  const tone=ctx.createOscillator(),env=ctx.createGain(),at=t+i*(name==='win'?.115:.056);
  tone.type=name==='break'?'triangle':'sine';tone.frequency.setValueAtTime(f,at);
  if(name==='water')tone.frequency.exponentialRampToValueAtTime(f*.52,at+.10);
  env.gain.setValueAtTime(.0001,at);env.gain.exponentialRampToValueAtTime(.048,at+.008);
  env.gain.exponentialRampToValueAtTime(.0001,at+(name==='win'?.34:.145));
  tone.connect(env).connect(ctx.destination);tone.onended=()=>{a.playing.delete(tone);tone.disconnect();env.disconnect()};
  tone.start(at);tone.stop(at+.38);a.playing.add(tone)
 })
}
function voiceToggle(){state.mute=!state.mute;if(state.mute)hush();else{unlock();play('place')}save();dirty=true}
function invalidate(){revision++;dirty=true;bank=0;last=performance.now();tip='';pressed=null}
function go(p){page=p;modal='';oldFloor='';hush();invalidate()}
function show(next){modal=next;invalidate()}
function defer(p){backPage=p;show('confirm')}
function leave(){save();go('home')}
function pause(){if(page==='battle'&&s&&!s.ending&&modal!=='pause'){hush();show('pause');save()}}
function start(i){
 s=state.run=P.create({...cfg,look:state.look,home:i});
 if(!s.raid&&state.bonus){s.food+=state.bonus;state.bonus=0}
 state.result=null;roomNo=i;speed=1;go('battle');save();play('place')
}
function resume(){
 if(!s)return go('home');
 roomNo=s.home;speed=1;go('battle')
}
function settle(){
 if(!s||state.result)return;
 const ok=s.ending==='won';
 state.rounds++;
 if(ok){
  state.wins++;state.marks++;if(s.raid)state.snacks+=s.food;
  if(s.level>=0){if(!state.badges.includes(s.level))state.badges.push(s.level);state.unlocked=Math.min(9,Math.max(state.unlocked,s.level+1))}
 }
 state.result={ok,reason:s.why,room:s.home,map:s.map,level:s.level,kills:s.kills,mode:s.mode,t:s.t-780,paid:s.spent,bites:s.raid?s.food:0,
  settings:{diff:s.diff,map:s.map,mode:s.mode,level:s.level,avatar:s.avatar,ally:s.ally,talent:s.talent}};
 state.run=null;s=null;save();go('result');play(ok?'win':'fail')
}
function finishRead(p='home'){state.result=null;save();go(p)}
function retry(next){
 const v=state.result;cfg=state.config={...v.settings};
 if(next){cfg.level=v.level+1;cfg.map=P.chapters[cfg.level][1]}
 finishRead('prep')
}
function register(key,label,x,y,w,h,fn){buttons.push({key,label:String(label),x,y,w,h,fn})}
function wire(){
 const present=new Set(buttons.map(a=>a.key));
 for(const el of Array.from(layer.children))if(!present.has(el.dataset.id))el.remove();
 for(const a of buttons){
  let b=doc.getElementById('btn-'+a.key);
  if(!b){
   b=doc.createElement('button');b.type='button';b.dataset.id=a.key;b.id='btn-'+a.key;
   b.onpointerdown=e=>{
    if(!e.isPrimary||e.button!==0)return;
    unlock();b.setPointerCapture(e.pointerId);b.dataset.pressed='';
    pressed={b,x:e.clientX,y:e.clientY,id:e.pointerId,rev:revision}
   };
   b.onpointermove=e=>{if(pressed?.id===e.pointerId&&Math.hypot(pressed.x-e.clientX,pressed.y-e.clientY)>11){pressed=null;delete b.dataset.pressed}};
   b.onpointercancel=()=>{pressed=null;delete b.dataset.pressed};
   b.onlostpointercapture=()=>{delete b.dataset.pressed};
   b.onpointerup=e=>{
    const hold=pressed;delete b.dataset.pressed;
    if(hold?.b!==b||e.pointerId!==hold.id)return;
    pressed=null;const r=b.getBoundingClientRect();
    if(hold.rev===revision&&Math.hypot(hold.x-e.clientX,hold.y-e.clientY)<=11&&e.clientX>=r.left&&e.clientX<=r.right&&e.clientY>=r.top&&e.clientY<=r.bottom)activate(b)
   };
   b.onclick=e=>{if(e.detail===0)activate(b)};
   layer.appendChild(b)
  }
  b.act=a.fn;if(b.getAttribute('aria-label')!==a.label)b.setAttribute('aria-label',a.label);
  const geometry=[a.x,a.y,a.w,a.h,H].join(',');
  if(b.box!==geometry){
   b.box=geometry;b.style.cssText='left:'+a.x/3.6+'%;top:'+100*a.y/H+'%;width:'+a.w/3.6+'%;height:'+100*a.h/H+'%;right:auto;bottom:auto'
  }
 }
}
function activate(b){
 if(!b.isConnected)return;
 unlock();if(b.dataset.id!=='sound')play('tap');
 b.act();dirty=true;draw()
}
const text=(v,x,y,w=328,px=15,c=cream,weight=650)=>U.text(g,String(v),x,y,w,px,c,weight);
const rect=(x,y,w,h,r,c)=>U.round(g,x,y,w,h,r,c);
function button(key,label,x,y,w,h,fn,kind='quiet',sub='',sz=16){
 const fg=SupperHouse.choice(g,x,y,w,h,kind);
 text(label,x+w/2,y+h/2+(sub?-1:5),w-8,sz,fg,750);
 if(sub)text(sub,x+w/2,y+h/2+16,w-8,13,fg,540);
 register(key,label+(sub?' '+sub:''),x,y,w,h,fn)
}
function hero(key,title,x,y,w,h,fn,note=''){U.action(g,x,y,w,h,title,true,note);register(key,title,x,y,w,h,fn)}
function header(name,sub,prev){
 g.fillStyle='#143b34';g.fillRect(0,0,360,H);g.fillStyle='#1f5146';g.fillRect(0,0,360,81);
 text(name,134,34,250,23);text(sub,134,61,247,14,'#f9d192');
 button('back','返回',270,13,79,54,prev);rect(0,79,360,2,0,'#c38c56')
}
function paper(x,y,w,h){rect(x,y,w,h,15,'#815537');rect(x+1,y+1,w-2,h-4,14,'#f9ecd0')}
function shield(){buttons=[];g.fillStyle='rgba(8,29,29,.69)';g.fillRect(0,0,360,H)}
function home(){
 SupperHouse.top(g,H,clock,stored?'守住今晚的晚餐':'临时模式 · 浏览器未保存进度',null,state.mute,stored);
 const daily=state.lastDay===new Date().toDateString();
 rect(150,8,114,37,18,'#29544e');
 text(daily?'守护灵 · '+P.talents[cfg.talent]:'今日食篮',207,32,105,14,gold);
 register('daily','守护灵与今日食篮',149,2,116,50,()=>go('daily'));
 register('sound',state.mute?'开启声音':'静音',274,2,81,50,voiceToggle);
 const name=s?(s.raid?'继续夜访':'继续守厨房'):'开始守灶';
 hero('start',name,26,H-212,308,60,()=>{if(s)resume();else{cfg.mode=0;cfg.level=-1;go('prep')}},
  s?P.rooms[s.home]+' · '+P.tiers[s.diff]+' · '+Math.floor(s.t/1000)+'秒':'选厨房 · 建设施 · 守住晚餐');
 for(let i=0;i<4;i++){
  const label=['章节手记','猫咪夜访','厨房图鉴','衣橱'][i],x=8+i*86;
  U.shortcut(g,x,H-130,86,label,['book','cat','bench','chef'][i]);
  register('link'+i,label,x,H-134,86,75,()=>{
   if(s&&i<2){defer(i===0?'chapters':'cats');return}
   pn=0;section=0;go(['chapters','cats','book','closet'][i])
  })
 }
 if(s)button('new','另开一局',12,H-56,123,52,()=>defer('prep'),'quiet','',15);
 text((s?'':'战绩  '+state.wins+' 胜 / '+state.rounds+' 局      ')+'章节 '+state.badges.length+'/10   ·   点心 '+state.snacks,s?243:180,H-22,s?210:330,14,soft);
 if(modal==='confirm'){
  shield();paper(16,H/2-105,328,210);text('替换正在进行的对局？',180,H/2-56,300,20,ink);
  text('原进度会保留到新一局实际开始。',180,H/2-12,292,15,brick);
  button('stay','保留进度',30,H/2+24,144,56,()=>show(''),'back');
  button('change','去选择',184,H/2+24,145,56,()=>{pn=0;if(backPage==='prep'){cfg.level=-1;cfg.mode=0}go(backPage)},'leaf')
 }
}
function daily(){
 header('守护灵与食篮','每局带上一位守护灵',()=>go('home'));
 for(let j=0;j<3;j++){
  const y=108+j*90;
  button('sp'+j,(cfg.talent===j?'✓  ':'')+P.talents[j],18,y,324,79,()=>{cfg.talent=j;save()},cfg.talent===j?'heat':'quiet',P.powers[j]+' · 冷却 20 秒',19)
 }
 text('每天的第一份食篮',180,H-218,320,20,gold);
 text('领取后，下一局守灶额外获得 18 食材',180,H-179);
 const taken=state.lastDay===new Date().toDateString();
 button('claim',state.bonus?'食篮已备好':taken?'今日已领取':'收下今日食篮',24,H-139,312,60,()=>{
  if(taken||state.bonus)return notify('食篮每日一份，不叠加');
  state.lastDay=new Date().toDateString();state.bonus=18;save();play('place')
 },taken||state.bonus?'quiet':'heat');
 text('已收集 '+state.marks+' 枚晚餐徽章',180,H-30,318,15,soft)
}
function pager(count,y=H-72){
 button('prev','上一页',13,y,112,54,()=>{pn=(pn+count-1)%count;invalidate()});
 text((pn+1)+' / '+count,180,y+33,87,17,gold);
 button('next','下一页',235,y,112,54,()=>{pn=(pn+1)%count;invalidate()})
}
function campaign(){
 header('章节手记','完成目标并守到出锅 · '+state.badges.length+'/10',()=>go('home'));
 for(let k=0;k<5;k++){
  const j=k+pn*5,c=P.chapters[j],locked=j>state.unlocked,y=99+k*(H-190)/5;
  button('ch'+j,(state.badges.includes(j)?'✓  ':'')+(j+1)+'  '+c[0],15,y,330,(H-190)/5-8,()=>{
   if(locked)return notify('先完成上一章');
   cfg.mode=0;cfg.level=j;cfg.map=c[1];go('prep')
  },locked?'dim':state.badges.includes(j)?'leaf':'heat',locked?'完成第 '+j+' 章后开放':c[3]+' · '+c[2]+' 秒',19)
 }
 pager(2)
}
function chooser(prefix,items,selected,y,fn){
 const w=(336-(items.length-1)*6)/items.length;
 items.forEach((a,j)=>button(prefix+j,a,12+j*(w+6),y,w,54,()=>{fn(j);invalidate()},selected===j?'heat':'quiet','',15))
}
function prep(){
 const c=cfg.level>=0?P.chapters[cfg.level]:null,raid=cfg.mode>2;
 header(c?c[0]:raid?'夜访计划':'今晚的准备',c?c[3]+' · '+c[2]+' 秒':raid?'拍门，取食三次后撤回':'点选空格建造，撑到出锅',()=>go(c?'chapters':raid?'cats':'home'));
 if(c){text('第 '+(cfg.level+1)+' 章  ·  '+c[0],180,126,316,23,gold)}
 else if(raid)chooser('mode',['快速 · 回合','实时 · 连续'],cfg.mode-3,99,j=>cfg.mode=3+j);
 else chooser('mode',P.modes,cfg.mode,99,j=>cfg.mode=j);
 text(c?'目标需保持到最后一秒':raid?(cfg.mode===3?'行动后推进时间，不限思考时间':'提前安排休息，躲过喷头') :['可以迁灶，也能给邻居援建','不能迁灶，专心布置自己的房间','要守住所有厨房，可在全图援建'][cfg.mode],180,181,330,14,soft);
 const top=202,h=Math.min(208,H-484);
 SupperRooms.paint(g,cfg.map%4,76,top,208,h,cfg.map,true);
 if(!c){
  for(const d of [-1,1])button(d===1?'mapNext':'mapPrev',d===1?'›':'‹',d===1?294:10,top+(h-64)/2,56,64,()=>{cfg.map=(cfg.map+27+d)%27;invalidate()},'quiet','',29)
 }
 text('地图 '+(cfg.map+1)+'  ·  '+P.maps[cfg.map]+'  /  '+P.paths[Math.floor(cfg.map/9)],180,top+h+26,325,16,gold);
 const baseY=H-237;
 chooser('tier',P.tiers,cfg.diff,baseY,j=>cfg.diff=j);
 if(raid){
  text(P.cats[cfg.avatar]+' 的搭档',180,H-159,308,15,soft);
  chooser('mate',['团子 · 减伤','栗子 · 拍门','蓝莓 · 回气'],cfg.ally,H-147,j=>cfg.ally=j)
 }else{
  chooser('talent',P.talents,cfg.talent,H-158,j=>cfg.talent=j);
  text('守护灵  ·  '+P.powers[cfg.talent],180,H-83,318,14,soft)
 }
 hero('choose',raid?'选择夜访目标':'选房入座',18,H-70,324,58,()=>{save();go('pick')})
}
function pick(){
 const raid=cfg.mode>2;
 header(raid?'今晚去哪一间？':'选择厨房',P.maps[cfg.map]+' · '+P.paths[Math.floor(cfg.map/9)],()=>go('prep'));
 const bh=(H-184)/2;
 for(let i=0;i<4;i++){
  const x=i%2?188:9,y=96+Math.floor(i/2)*(bh+12);
  SupperRooms.paint(g,i,x,y,163,bh,cfg.map,true);
  Cast.chef(g,raid?i:state.look,x+89,y+bh*.63,1.04,clock,i%2===0?1:-1);
  rect(x+4,y+bh-64,155,60,9,'#174239');
  text(P.rooms[i],x+81,y+bh-40,150,17,cream);
  text(raid?'门耐久 '+([64,82,98][cfg.diff]+i*4):P.perks[i],x+81,y+bh-16,149,14,gold);
  register('room'+i,P.rooms[i],x,y,163,bh,()=>start(i))
 }
 text(raid?'点厨房进入夜访，留意水花':'点房间立即入座 · 建造后可再点升级',180,H-25,342,15,gold)
}
function closet(cats){
 const title=cats?'挑选夜访猫咪':'主厨衣橱',id=cats?cfg.avatar:state.look;
 header(title,cats?'19 只猫 · 选好搭档就出发':'13 套装扮 · 点选后自动保存',()=>go('home'));
 const hh=H-503,top=96;
 SupperRooms.paint(g,1,15,top,330,hh,0,true);
 rect(24,top+hh*.19,157,hh*.71,10,'#154137');
 text(cats?P.cats[id]:P.outfits[id],103,top+hh*.47,142,19,gold);
 text(cats?P.pets[id%5]+' · 拍门 '+(7+id%4):'当前穿戴',103,top+hh*.47+29,143,14);
 if(cats)Cast.cat(g,id,252,top+hh*.86,Math.min(2.07,hh/67),-1,clock,{walk:clock*.022});
 else Cast.chef(g,id,266,top+hh*.9,Math.min(2.36,hh/72),clock);
 let n=cats?19:13;
 for(let j=0;j<9&&pn*9+j<n;j++){
  const a=j+pn*9,x=12+(j%3)*114,y=H-397+Math.floor(j/3)*103,on=id===a;
  const fg=SupperHouse.choice(g,x,y,108,96,on?'heat':'back');
  if(cats)Cast.cat(g,a,x+54,y+60,1.1,1,on?clock:760);
  else Cast.chef(g,a,x+59,y+64,1,670);
  text((on?'✓ ':'')+(cats?P.cats[a]:P.outfits[a]),x+54,y+85,98,14,fg);
  register('pick'+a,cats?P.cats[a]:P.outfits[a],x,y,108,96,()=>{if(cats)cfg.avatar=a;else state.look=a;save();invalidate()})
 }
 if(!cats)pager(2);
 else{
  button('prev','‹',12,H-76,54,60,()=>{pn=(pn+2)%3;invalidate()},'quiet','',24);
  hero('visit','夜访计划',72,H-76,216,60,()=>{cfg.mode=3;cfg.level=-1;go('prep')},'第 '+(pn+1)+' / 3 页 · '+P.cats[id]);
  button('next','›',294,H-76,54,60,()=>{pn=(pn+1)%3;invalidate()},'quiet','',24)
 }
}
function library(){
 header('厨房图鉴','68 件设施 · 点开查看各级数值',()=>go('home'));
 chooser('family',P.groups,section,93,j=>{section=j;pn=0});
 const list=P.menu.filter(m=>m.group===section);
 for(const [j,m] of list.slice(pn*6,pn*6+6).entries()){
  const x=11+(j%2)*171,y=160+Math.floor(j/2)*(H-248)/3,h=(H-248)/3-8;
  paper(x,y,166,h);Stage.device(g,m.id,x+83,y+h*.33,1.28);
  text(m.name,x+83,y+h*.63,152,17,ink);text(m.price+' 食材 · 需电 '+m.power,x+83,y+h*.84,151,14,dark);
  register('item'+m.id,m.name,x,y,166,h,()=>{choice=m.id;record=1;show('info')})
 }
 pager(Math.ceil(list.length/6));
 if(modal==='info'){
  const m=P.menu[choice],y=(H-370)/2;
  shield();paper(13,y,334,370);Stage.device(g,m.id,180,y+62,1.9);
  text(m.name+'  ·  '+record+' 级',180,y+122,289,21,ink);
  text(P.benefit(m.id,record),180,y+162,304,16,dark);
  text((record===1?'建造 ':'本次升级 ')+P.bill(m.id,record-1)+' 食材 · 需电 '+m.power,180,y+192,300,15,brick);
  for(const d of [-1,1])button(d<0?'less':'more',d<0?'上一级':'下一级',d<0?30:188,y+219,142,55,()=>{
   record=1+(record-1+d+m.cap)%m.cap;invalidate()
  },'leaf');
  button('close','返回图鉴',30,y+291,300,56,()=>show(''),'back')
 }
}
function background(q){
 const key=[q.map,q.i,H,D,canvas.width,canvas.height].join('/');
 if(key!==oldFloor){
  under.setTransform(canvas.width/360,0,0,canvas.height/H,0,0);Stage.floor(under,q);oldFloor=key
 }
}
function screen(q,i){
 const r=s.squad[i],p=P.power(r),sec=Math.max(0,Math.ceil((s.limit-s.t)/1000)),raid=s.raid;
 g.fillStyle='#113a33';g.fillRect(0,0,360,87);g.fillRect(0,H-147,360,147);
 const energy=raid?'气力 '+s.energy+'/6':'电 '+p.supply+'/'+p.need;
 text(raid?P.cats[s.avatar]:P.rooms[i],54,25,102,17);
 text(sec+' 秒',152,25,78,17,gold);
 text(raid?'点心 '+s.food+'/3':'食材 '+s.food,237,25,92,16,gold);
 const hp=raid?s.paws:r.hp,max=raid?s.maxPaws:r.maxHp;
 for(let j=0;j<2;j++){
  const x=6+95*j,num=j?hp:r.door,cap=j?max:r.maxDoor;
  rect(x,36,91,42,8,num<cap*.32?'#85391f':'#215548');
  SupperHouse.icon(g,j?1:2,x+2,42,20);text(num+'/'+cap,x+54,58,66,14);
  StageBar(x+6,66,79,num/cap,j?'#a0e39d':'#ffce81')
 }
 rect(198,36,82,42,8,p.ok?'#214d42':'#863d28');
 text(energy,239,56,77,14,gold);text(raid?'技能耗 3':!p.ok?'电力不足':'供给 / 需求',239,72,77,12,cream);
 button('pause','暂停',286,9,66,68,pause,'quiet');
 let detail='';
 if(raid){
  if(s.escape)detail='点心到手，撤离中';
  else if(s.t<s.until)detail=s.banner;
  else if(!r.door)detail='点取食 · 还需 '+(3-s.food)+' 份';
  else detail=P.pets[s.avatar%5]+' · '+['延迟喷水','强力拍门','恢复体力','快速连拍','缩短冷却'][s.avatar%5]+' · 拍门回气'
 }else{
  const c=P.chapters[s.level],[n,goal]=P.task(s),suggestion=P.guide(r,s.food).message;
  if(i===s.home&&s.warning&&s.t<s.until)detail=s.warning+'来了 · '+(!p.ok?'缺电，建发电机':suggestion||'点设施可升级');
  else if(i===s.home&&r.cats.length>1)detail='来猫 '+r.cats.length+' 只 · '+(r.door?'门耐久 '+r.door:'已破门，保护主厨')+' · '+(p.ok?'守住灶台':'电力不足');
  else if(i!==s.home)detail='援建使用你的食材 · 本房收益归队友';
  else if(s.t<s.travel)detail='正在迁灶 · 抵达后恢复收入';
  else if(!p.ok)detail='电力不足 · 点空格建工坊发电机';
  else if(s.t<s.until)detail=s.banner;
  else if(suggestion)detail=suggestion;
  else if(c&&goal)detail=c[3]+'  ·  '+n+'/'+goal+'  ·  守到出锅';
  else if(s.mode===2)detail='护送伙伴 · 全图中点邻居可援建';
  else detail='点设施升级 · 每秒 +'+P.income(r)+' 食材 · 赶走 '+s.kills+' 只'
 }
 text(detail,180,H-124,348,15,gold);
 if(raid){
  const busy=s.pounce||s.t<s.next||s.escape||s.mode===3&&s.t<s.raidStep,rest=s.t<s.ready,skill=s.energy<3||s.t<s.pet||!r.door;
  const press=(kind)=>{if(!P.raidAction(s,kind)){notify(busy?'等上一拍结束':kind==='rest'?'还在休息间隔':!r.door?'门已经打开':'气力或冷却不足',700);return}
   save();dirty=true};
  button('paw',s.escape?'撤回中':busy?'动作中':r.door?'拍门':'取食',9,H-111,140,66,()=>press('paw'),busy?'quiet':'heat',s.escape?'已取齐':r.door?'耐久 −'+(7+s.avatar%4):'点心 +1',20);
  button('special',P.pets[s.avatar%5],154,H-111,94,66,()=>press('special'),busy||skill?'quiet':'leaf',s.t<s.pet?Math.ceil((s.pet-s.t)/1000)+' 秒':'气力 −3');
  button('rest','休息',253,H-111,98,66,()=>press('rest'),rest?'quiet':'leaf',rest?Math.ceil((s.ready-s.t)/1000)+' 秒':'体力 +16');
  text((s.mode===3?'回合 · 等你行动':'实时')+'   /   '+['团子挡水','栗子助攻','蓝莓回气'][s.ally]+'  ·  '+(s.escape?'返回中':'喷水 '+Math.max(0,Math.ceil((s.incoming-s.t)/100)/10)+' 秒'),180,H-18,342,14,soft)
 }else{
  const foreign=i!==s.home;
  const act=(type)=>pay({type,i});
  if(foreign){
   button('own','回到己灶',9,H-111,165,59,()=>{roomNo=s.home;show('')},'heat');
   button('move',s.mode===1?'经典模式不可迁灶':'迁灶 · 18 食材',183,H-111,168,59,()=>s.mode===1?notify('此模式只允许援建'):act('move'),'leaf')
  }else{
   const fix=P.offer(s,{type:'fix'}),st=P.offer(s,{type:'stove'}),ready=s.t>=s.ready;
   button('fix','修门',8,H-111,81,64,()=>act('fix'),fix.ok?'leaf':'quiet',fix.cost?'12 食材':'完好');
   button('stove','升灶 '+r.stove,94,H-111,90,64,()=>act('stove'),st.ok?'leaf':'quiet',st.cost?st.cost+' 食材':'已满级');
   button('spirit',P.talents[s.talent],189,H-111,81,64,()=>{
    if(P.spirit(s)){play('freeze');save()}else notify(!ready?'守护灵恢复中':s.talent===0?'等猫进场再用':'当前无需修复')
   },ready?'heat':'quiet',ready?'可用':Math.ceil((s.ready-s.t)/1000)+' 秒')
  }
  button('atlas','全图',foreign?8:276,foreign?H-44:H-111,foreign?133:76,foreign?39:64,()=>show('atlas'),'quiet',foreign?'':'援建');
  const status=foreign?'点空格进行援建':P.powers[s.talent];
  text(status,foreign?239:121,H-19,foreign?188:236,14,soft);
  if(!foreign)button('speed',speed+'× 速度',247,H-43,105,38,()=>{speed=speed===2?1:2;dirty=true},'quiet','',14);
  q.slots.forEach(([x,y],k)=>{
   register('tile'+k,r.tiles[k]?P.menu[r.tiles[k].id].name:'空地 '+(k+1),(q.rev?360-x:x)-34,y-26,68,52,()=>{
    if(s.t<s.travel)return notify('主厨正在赶路');
    slot=k;section=0;pn=0;choice=r.tiles[k]?.id??0;show(r.tiles[k]?'upgrade':'list')
   })
  });
  register('door','点击修门',(q.rev?360-70:70)-26,q.door-42,52,84,()=>act('fix'));
 }
}
function StageBar(x,y,w,part,color){
 rect(x,y,w,5,2.5,'#0c2921');if(part>0)rect(x,y,Math.max(2,w*part),5,2.5,color)
}
function pay(a){
 const q=P.offer(s,a);
 if(!P.order(s,a)){notify(q.reason);return}
 if(a.type==='move')roomNo=s.home;
 show('');play('place');save()
}
function counter(r,q){
 buttons=[];const own=s.home===r.i,px=(q.rev?360-q.slots[slot][0]:q.slots[slot][0]);
 const x=px>188?7:153,w=200,focus=q.slots[slot][1],rowH=54;
 const shelf=modal==='list',catalog=P.menu.filter(m=>m.group===section),pages=Math.ceil(catalog.length/3);
 const h=shelf?389:modal==='confirmSell'?228:345,y=87+(q.height-h)/2;
 rect(px-33,focus-26,66,52,9,'rgba(255,224,151,.4)');g.lineWidth=2;g.strokeStyle='#ffdb62';g.stroke();
 rect(x-2,y-2,w+4,h+4,13,'#f5c37b');rect(x,y,w,h,12,'#173e35');
 const m=r.tiles[slot];
 text((own?'空地 ':'援建 ')+(slot+1)+' · '+s.food+' 粮',x+69,y+29,126,15,gold);
 button('close','关闭',x+135,y+5,60,51,()=>show(''),'quiet','',14);
 if(shelf){
  for(let j=0;j<4;j++){
   const atX=x+5+(j%2)*96,atY=y+60+Math.floor(j/2)*52;
   button('family'+j,P.groups[j],atX,atY,93,50,()=>{section=j;pn=0;invalidate()},j===section?'heat':'leaf','',14)
  }
  catalog.slice(pn*3,pn*3+3).forEach((a,k)=>{
   const py=y+165+k*56,poor=s.food<a.price;
   rect(x+6,py,188,53,6,a.id===0?'#ffe09a':poor?'#eadac0':'#fff4d6');Stage.device(g,a.id,x+31,py+29,.89);
   text(a.name,x+119,py+22,127,16,ink);
   text(a.price+' 食材'+(poor?' · 差 '+(a.price-s.food):a.power?' · 需电 '+a.power:''),x+119,py+43,129,14,poor?brick:dark);
   register('offer'+a.id,a.name+' '+a.price+' 食材',x+6,py,188,53,()=>{choice=a.id;show('quote')})
  });
  for(const d of [-1,1])button(d<0?'prev':'next',d<0?'上页':'下页',d<0?x+6:x+126,y+h-56,68,53,()=>{pn=(pn+pages+d)%pages;invalidate()},'leaf','',15);
  text((pn+1)+'/'+pages,x+100,y+h-25,52,14)
 }else if(modal==='confirmSell'){
  const a={type:'sell',slot,i:r.i};
  text('回收 '+P.menu[m.id].name+'？',x+100,y+98,180,18);
  text('返还 '+(-P.offer(s,a).cost)+' 食材',x+100,y+136,180,16,gold);
  button('cancel','取消',x+6,y+159,90,54,()=>show('upgrade'),'back');
  button('sell','回收',x+102,y+159,92,54,()=>pay(a),'alert')
 }else{
  const id=m?m.id:choice,next=m?Math.min(m.l+1,P.menu[id].cap):1;
  const a={type:m?'up':'buy',id,slot,i:r.i},bill=P.offer(s,a);
  const probe={...r,tiles:r.tiles.slice()};probe.tiles[slot]={id,l:next};
  const p=P.power(probe),blocked=!(p.ok||!P.menu[id].power);
  const name=P.menu[id].name;
  text(name+(m?' '+m.l+'级':''),x+100,y+87,185,20);
  const desc=P.benefit(id,next).split(' / ');
  text((m&&next!==m.l?'升至 ':'')+desc[0],x+100,y+125,188,15,cream);
  text(desc[1]?'间隔 '+desc[1]:'持续生效',x+100,y+150,180,14,soft);
  text('供电 '+p.supply+' / 需求 '+p.need,x+100,y+178,181,15,p.ok?cream:gold);
  text(blocked?'缺电，建好后暂不运行':!p.ok?'仍需补充电力':bill.cost==null?'已满级':bill.ok?'支付后还剩 '+(s.food-bill.cost)+' 食材':bill.reason,x+100,y+202,185,14,gold);
  button('commit',bill.cost==null?'已满级':(m?'升级 ':'建造 ')+bill.cost+' 食材',x+6,y+216,188,rowH,()=>{
   if(!bill.ok)return notify(bill.reason);
   if(blocked&&modal!=='buyDark'){show('buyDark');notify('缺少电力，仍要建造请再点一次');return}
   pay(a)
  },bill.ok?'heat':'quiet');
  button('cancel',m?'回收 · 返 '+Math.floor(m.paid*.55):'返回列表',x+6,y+278,188,rowH,()=>show(m?'confirmSell':'list'),m?'quiet':'leaf')
 }
 text('选购时暂停 · 关闭后继续',180,H-124,330,15,gold)
}
function battle(){
 const r=s.squad[roomNo],q=Stage.plan(H,s.map,roomNo);
 background(q);Stage.game(g,s,q,roomNo!==s.home);screen(q,roomNo);
 if(s.ending){buttons=[];return}
 if(modal==='pause'){
  shield();const y=(H-355)/2;
  rect(21,y,318,355,19,'#ddaf6b');rect(23,y+2,314,351,17,'#123e34');
  text('厨房暂歇',180,y+48,280,25);
  text(P.rooms[s.home]+' · '+Math.floor(s.t/1000)+' 秒 · '+(stored?'已保存':'本次有效'),180,y+84,300,15,gold);
  hero('resume',s.raid?'继续夜访':'继续守灶',38,y+107,284,58,()=>show(''));
  button('sound',state.mute?'声音关':'声音开',38,y+179,137,54,voiceToggle);
  button('help','玩法',183,y+179,139,54,()=>show('help'));
  button('leave','保存并返回标题',38,y+245,284,59,leave,'leaf');
  text('回来时从这里继续',180,y+332,290,14,soft)
 }else if(modal==='help'){
  shield();paper(14,H/2-175,332,350);const y=H/2-121;
  text('厨房便笺',180,y,300,22,ink);
  const lines=s.raid?['拍门回气，3 点气力可以释放技能','门开后点击取食，拿齐三份自动撤回','休息会恢复体力和 1 点气力','留意底部的喷水倒计时']:['点空位选建造，点设施升级或回收','供电低于需求时，需电设施会停止','点门可修复，点全图可帮助其他厨房','点守护灵发动 '+P.powers[s.talent]];
  lines.forEach((x,j)=>text(x,180,y+47+37*j,303,15,dark));
  button('ok','知道了',43,y+216,274,55,()=>show('pause'),'leaf')
 }else if(modal==='atlas'){
  buttons=[];g.fillStyle='#123831';g.fillRect(0,0,360,H);
  text('厨房巡览 · 暂停中',180,46,320,21);
  text(P.paths[Math.floor(s.map/9)]+' · 点邻居厨房援建或迁灶',180,75,325,14,gold);
  const rects=Stage.overview(g,s,90,H-183);
  rects.forEach(([x,y,w,h],i)=>register('focus'+i,P.rooms[i],x,y,w,h,()=>{
    if(!s.squad[i].hp)return notify('该房间已失守');
    roomNo=i;show('')
  }));
  button('own','回到己灶',14,H-76,162,57,()=>{roomNo=s.home;show('')},'heat');
  button('close','返回',185,H-76,162,57,()=>show(''))
 }else if(modal){
  g.fillStyle='#113a33';g.fillRect(0,H-146,360,34);g.fillStyle='rgba(6,29,24,.57)';g.fillRect(0,H-112,360,112);g.fillRect(282,4,78,78);counter(r,q)
 }
}
function result(){
 const a=state.result;
 const y=H*.46;
 g.fillStyle='#123930';g.fillRect(0,0,360,H);SupperRooms.paint(g,a.room,9,12,342,y-16,a.map,true);
 Cast.chef(g,state.look,250,y-41,1.9,clock);
 Cast.cat(g,a.mode>2?a.settings.avatar:0,109,y-44,1.62,1,clock);
 text(a.ok?(a.mode>2?'点心到手':'晚餐出锅'):(a.mode>2?'被发现了':'今晚再试试'),180,y+40,310,27,gold);
 text(a.reason,180,y+73,320,16,cream);
 text((a.mode>2?'带到窗边 '+(a.ok?a.bites:0)+' 份点心':'赶走 '+a.kills+' 只猫 · 净用 '+a.paid+' 食材')+'  ·  '+Math.ceil(a.t/1000)+' 秒',180,y+107,340,14,soft);
 text(a.ok?'晚餐徽章 +1 · 已入账':'已保留先前的徽章和章节',180,y+142,320,15,gold);
 const next=a.ok&&a.level>=0&&a.level<9;
 hero('again',next?'下一章':a.ok?'再来一局':'再试一次',20,H-157,320,60,()=>retry(next));
 button('done','返回大厅',20,H-84,320,57,()=>finishRead())
}
function resize(){
 const style=getComputedStyle(doc.body),cut=(k)=>parseFloat(style[k])||0;
 const w=innerWidth-cut('paddingLeft')-cut('paddingRight'),h=innerHeight-cut('paddingTop')-cut('paddingBottom');
 H=clamp(Math.round(h*360/w),640,850);scale=Math.min(w/360,h/H);
 main.style.width=360*scale+'px';main.style.height=H*scale+'px';
 D=devicePixelRatio||1;
 for(const c of [canvas,base]){c.width=Math.round(360*scale*D);c.height=Math.round(H*scale*D)}
 oldFloor='';invalidate();draw()
}
function draw(){
 g.setTransform(canvas.width/360,0,0,canvas.height/H,0,0);
 g.clearRect(0,0,360,H);buttons=[];
 if(page==='home')home();else if(page==='daily')daily();else if(page==='chapters')campaign();
 else if(page==='prep')prep();else if(page==='pick')pick();else if(page==='cats'||page==='closet')closet(page==='cats');
 else if(page==='book')library();else if(page==='battle')battle();else if(page==='result')result();
 if(tip&&performance.now()<expiry){
  const y=page==='battle'?H-144:77;
  rect(5,y,350,32,8,'#7b3825');text(tip,180,y+22,336,14,'#fff7cf')
 }
 wire();dirty=false
}
function update(){
 const before=s.t;P.tick(s);if(before===s.t)return;
 const r=s.squad[roomNo];
 const e=r.fx.findLast? r.fx.findLast(a=>a.t===s.t):r.fx.slice().reverse().find(a=>a.t===s.t);
 if(e)play(e.type===6?'break':e.type===1?'freeze':e.type===8?'eat':'water');
 if(s.ending&&s.t>=s.close){settle();return}
 if(s.t-posted>=1400||posted>s.t||s.ending&&s.close===s.t+780){
  posted=s.t;save()
 }
 if(!s.ending&&!r.hp&&roomNo!==s.home){roomNo=s.home;show('')}
}
function loop(now){
 requestAnimationFrame(loop);
 if(doc.hidden)return;
 const dt=last?clamp(now-last,0,200):0;last=now;clock+=dt;
 if(tip&&now>=expiry){tip='';dirty=true}
 if(page==='battle'&&!modal&&s){
  const frameT=s.t;bank+=dt*speed;
  while(bank>=20&&s&&page==='battle'&&!modal){bank-=20;update()}
  dirty=dirty||s?.mode!==3||frameT!==s?.t
 }
 if(dirty||!modal&&['home','closet','cats','pick','result'].includes(page))draw()
}
function escape(){
 if(modal==='help')show('pause');
 else if(modal==='pause'||modal)show('');
 else if(page==='battle')pause();
 else if(page==='result')finishRead();
 else if(page==='pick')go('prep');
 else if(page!=='home')go('home')
}
addEventListener('keydown',e=>{if(e.key==='Escape'&&!e.repeat){e.preventDefault();escape()}});
function backgrounded(){hush();if(s&&page==='battle')pause();save();last=0}
doc.addEventListener('visibilitychange',()=>{if(doc.hidden)backgrounded();else{last=0;dirty=true}});
addEventListener('pagehide',backgrounded);addEventListener('blur',()=>{if(page==='battle'&&!modal)backgrounded()});
addEventListener('resize',resize);resize();requestAnimationFrame(loop)
})();
