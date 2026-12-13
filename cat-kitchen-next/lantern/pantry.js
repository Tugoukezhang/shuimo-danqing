/* 灯火晚餐 · 独立试玩分支。单位为模拟时钟毫秒。所有支付和影响由本模块提交。 */
const Pantry=(()=>{
'use strict';
const clamp=(v,a,b)=>Math.max(a,Math.min(v,b)),round=Math.round,
groups=['水花','暖炉','工坊','守护'],
outfits='田园围裙 樱桃披肩 绿茶背带 海盐蓝衫 阳光麦穗 莓果方巾 柠檬短褂 蓝莓工服 雪松长衫 可可围裙 杏花和服 芋泥软帽 瓷白礼服'.split(' '),
hues=['#427653','#af4643','#559a82','#3b6491','#db933d','#99435f','#bd8223','#46507e','#285e52','#855237','#d47871','#745b92','#c1aa88'],
cats='橘猫 奶牛猫 山竹 白桃 雪团 虎斑 栗子 三花 墨点 箭尾 豆包 绒球 蓝灰 柚子 花卷 焦糖 竹叶 云朵 金铃'.split(' '),
coats=['#e8913c','#40404b','#97694c','#edb498','#f6e4ca','#ac8770','#ac6042','#f8dbac','#383442','#7e7e85','#e5bb85','#f6be9a','#7d94aa','#f5a23a','#ba917c','#bd723a','#706051','#d1d5cd','#d89941'],
pets=['蹑足','蓄力','暖爪','灵巧','分心'],
rooms=['窗边小灶','香草厨房','森林厨房','铜壶工坊'],
perks=['开局多 14 食材','主厨多 24 体力','房门多 38 耐久','常驻多 2 电力'],
talents=['春雨','壁炉','风铃'],
powers=['全场冻结 4 秒','门修 35 · 厨师回 15','食材立即 +24'],
modes=['追香巡灶','经典守房','护送伙伴'],tiers=['新手','标准','进阶'],
chapters=[
 ['第一勺汤',0,60,'守到晚餐出锅',0,0],
 ['香草满窗',2,68,'灶台升到 3 级',1,3],
 ['长廊水声',5,76,'赶走 5 只猫',2,5],
 ['捡到的风铃',9,80,'总供电达到 5',3,5],
 ['铜壶的火候',11,86,'至少 4 件设施',4,4],
 ['一席暖汤',14,90,'菜品收入达到 5',5,5],
 ['晚霞的信',18,94,'赶走 9 只猫',2,9],
 ['钟楼茶会',21,98,'灶台升到 5 级',1,5],
 ['窗外的灯',24,106,'至少 6 件设施',4,6],
 ['团圆晚餐',26,120,'赶走 14 只猫',2,14]
];
const maps='晨露 杏花 小溪 绿篱 蜂巢 竹影 晴窗 松果 夕照 雾园 月桂 荷叶 雨巷 藤架 青苔 露台 茶棚 风铃 暮色 红瓦 旧塔 蓝调 菜市 星桥 银钟 守夜 晚宴'.split(' ');
const paths=['中央直廊','错层支廊','环形双廊'];
// [name, class, family, cost, power needed, base output, step, period]
const menu=[],ranges=[[0,5],[5,9],[9,13],[13,17]];
function shelf(i,names,c,p,k,d,ms){
 const group=ranges.findIndex(([a,b])=>i>=a&&i<b);
 names.split(' ').forEach((name,v)=>{
  const id=menu.length, period=ms?round(ms*[1,.69,1.47,1.08][v]/20)*20:0;
  menu.push({id,name,group,f:i,v,price:c+[0,6,11,17][v],power:p+(v===3&&i<5?1:0),
   base:Math.max(1,round(k*(ms?[1,.79,1.78,1.41]:[1,1.3,1.65,2])[v])),growth:d+(v===2?1:0),period,cap:id===0||id===56?6:5})
 })
}
shelf(0,'喷水器 细雨壶 山泉罐 双管喷头',27,0,8,4,1200);
shelf(1,'冰霜喷头 冰沙机 雪松塔 落雪壶',35,2,5,3,1780);
shelf(2,'浪花盆 旋流壶 瀑布缸 潮汐池',44,2,5,3,1940);
shelf(3,'胡椒磨 小辣罐 辣根臼 火椒瓶',36,1,10,5,1740);
shelf(4,'薄荷扇 叶片扇 排汽风轮 风铃扇',32,1,4,3,2020);
shelf(5,'小菜园 芽苗箱 玻璃花房 暖田',23,0,2,1,3200);
shelf(6,'回水槽 细滤槽 蓄水桶 净水池',21,0,2,1,0);
shelf(7,'冻水轮 小冰轮 霜花轴 水晶轮',31,0,2,1,0);
shelf(8,'酵母罐 面团碗 麦种筐 发酵桶',37,0,4,2,4700);
shelf(9,'发电机 脚踏轮 柴火炉 风车',21,0,3,1,0);
shelf(10,'修门锤 木钉盒 木工台 修门铺',26,0,6,3,2600);
shelf(11,'磨刀石 研磨碗 调味架 香料柜',30,1,2,1,0);
shelf(12,'中继器 铜接头 电容架 中控柜',28,0,2,1,0);
shelf(13,'温汤盅 清汤碗 南瓜锅 浓汤煲',27,1,6,3,3100);
shelf(14,'密封柜 木扣柜 铜锁柜 双层柜',32,0,2,1,0);
shelf(15,'琥珀灯 提灯 蜂蜡盏 星光灯',39,2,8,4,4100);
shelf(16,'茶点盘 小饼罐 奶油盒 蜂蜜罐',33,1,4,2,2440);
const value=(id,l)=>menu[id].base+(l-1)*menu[id].growth;
const bill=(id,l)=>l===0?menu[id].price:l>=menu[id].cap?null:Math.ceil(menu[id].price*(.53+.39*l));
function benefit(id,l){
 const a=menu[id],n=value(id,l);
 const desc=['水花伤害 '+n,'伤害 '+n+' · 冻结 0.7 秒','全体伤害 '+n,'强攻 '+n+' · 破护甲','伤害 '+n+' · 吹退来猫',
 '产出 '+n+' 食材','水花每 5 次 +'+n+' 食材','冻住目标 +'+n+' 食材','存粮 20 以上 +'+n+' 食材',
 '常驻供电 +'+n,'恢复 '+n+' 门耐久','水花类伤害 +'+n,'供电 +'+n+' · 常驻',
 '主厨恢复 '+n,'门减伤 '+n+' · 总上限 12','两层各加 '+n+' 盾','全场减速 '+Math.min(65,n*4)+'%'][a.f];
 return desc+(a.period?' / '+(a.period/1000).toFixed(2).replace(/0$/,'')+'秒':'')
}
function power(r){
 let supply=r.base,need=0;
 for(const m of r.tiles)if(m){
  const f=menu[m.id].f;if(f===9||f===12)supply+=value(m.id,m.l);
  need+=menu[m.id].power
 }
 return {supply,need,ok:supply>=need}
}
const usable=(m,p)=>!menu[m.id].power||p.ok;
function total(r,f,p=power(r)){
 let sum=0;for(const m of r.tiles)if(m&&menu[m.id].f===f&&usable(m,p))sum+=value(m.id,m.l);return sum
}
const routeLen=(map,no)=>Math.round([319,366,429][Math.floor(map/9)]+(map%3)*12+((no+map)%4)*9);
function room(i,diff,map){
 const door=106+(i===2?38:0)+(diff===0?18:0),hp=64+(i===1?24:0);
 return {i,door,hp,maxDoor:door,maxHp:hp,base:1+(i===3?2:0),tiles:Array(8).fill(null),ward:0,safe:0,hit:-1000,last:-1000,
  stove:1,stock:28,catch:0,drops:0,length:routeLen(map,i),cats:[],shots:[],fx:[]}
}
function create(o){
 const {map,level,mode,diff,avatar,home,talent}=o;
 const stage=level>=0?chapters[level]:null,raid=mode>2;
 const s={...o,t:0,limit:(raid?(mode===3?26:40):(stage?stage[2]:[95,105,110][mode]))*1000,
  food:[54,44,38][diff]+(home===0?14:0),squad:[0,1,2,3].map(i=>room(i,diff,map)),
  wave:0,spawn:4000,harvest:1000,ai:3500,kills:0,spent:0,seq:0,ready:0,travel:0,close:0,alarm:0,
  ending:'',why:'',banner:'',until:0,aid:0,aidAt:0,raid,version:1,damage:0};
 if(raid){
  const r=s.squad[home];
  r.maxDoor=r.door=[64,82,98][diff]+home*4;
  s.paws=[105,92,84][diff]+(avatar%4)*4;s.maxPaws=s.paws;
  s.incoming=3500;s.energy=4;s.pounce=null;s.pet=0;s.food=0;s.escape=0;
  s.raidStep=0;s.next=0;s.hurt=-1000;s.energyAt=1900
 }
 return s
}
function fx(s,r,type,slot=-1,who=-1,amt=0,at=null){
 r.fx.push({t:s.t,type,slot,who,amt,at});if(r.fx.length>26)r.fx.shift()
}
function say(s,msg,d=1750){s.banner=msg;s.until=s.t+d;s.warning=''}
function finish(s,res,why){if(!s.ending){s.ending=res;s.why=why;s.close=s.t+780}}
function task(s){
 if(s.level<0)return [0,0];
 const c=chapters[s.level],r=s.squad[s.home];
 return [[0,r.stove,s.kills,power(r).supply,r.tiles.filter(Boolean).length,income(r)][c[4]],c[5]]
}
function income(r){return r.stove+1}
function offer(s,action){
 const {type,slot,id}=action,r=s.squad[action.i??s.home],m=r?.tiles[slot];
 if(!r||s.ending||s.raid||!r.hp)return {ok:false,reason:'厨房不可用'};
 let cost,what;
 if(type==='buy'&&Number.isInteger(slot)&&slot>=0&&slot<8&&!m&&menu[id]){cost=bill(id,0);what=menu[id].name}
 else if(type==='up'&&m){cost=bill(m.id,m.l);what='升级 '+menu[m.id].name}
 else if(type==='sell'&&m){cost=-Math.floor(m.paid*.55);what='回收'}
 else if(type==='stove'){cost=r.stove>=7?null:20+r.stove*11;what='升灶'}
 else if(type==='fix'){cost=r.door>=r.maxDoor?null:12;what='修门'}
 else if(type==='move'&&r.i!==s.home&&s.mode!==1&&s.travel<=s.t){cost=18;what='迁灶'}
 else return {ok:false,reason:'当前不可操作'};
 if(cost===null)return {ok:false,reason:type==='fix'?'门已完好':'已满级'};
 return {cost,what,ok:cost<=s.food,reason:cost<=s.food?'':'差 '+(cost-s.food)+' 食材'}
}
function order(s,a){
 const q=offer(s,a);if(!q.ok)return false;
 const r=s.squad[a.i??s.home],m=r.tiles[a.slot],kind=a.type;
 s.food-=q.cost;s.spent+=q.cost;
 if(kind==='buy')r.tiles[a.slot]={id:a.id,l:1,paid:q.cost,ready:s.t+Math.min(900,menu[a.id].period||0)};
 if(kind==='up'){m.l++;m.paid+=q.cost}
 if(kind==='sell')r.tiles[a.slot]=null;
 if(kind==='stove')r.stove++;
 if(kind==='fix'){r.door=Math.min(r.maxDoor,r.door+38);r.hit=s.t;r.hitDoor=true}
 if(kind==='move'){
  s.from=s.home;s.home=r.i;s.travel=s.t+1500+Math.abs(s.from-r.i)*300;r.stock=0
 }
 fx(s,r,kind==='fix'?3:8,a.slot??-1,-1,-q.cost);
 say(s,(r.i!==s.home?'援建 · ':'')+q.what+(q.cost<0?' +':' −')+Math.abs(q.cost)+' 食材');
 return true
}
function spirit(s){
 if(s.raid||s.ending||s.ready>s.t||s.travel>s.t)return false;
 const r=s.squad[s.home];
 if(s.talent===0&&!r.cats.length)return false;
 if(s.talent===1&&r.door===r.maxDoor&&r.hp===r.maxHp)return false;
 if(s.talent===0)for(const c of r.cats){c.ice=Math.max(c.ice,s.t+4000);fx(s,r,1,-2,c.j,0,{dist:c.dist,slot:c.slot,inside:c.inside})}
 if(s.talent===1){if(r.door<r.maxDoor)fx(s,r,3);if(r.hp<r.maxHp)fx(s,r,4,-2);r.door=Math.min(r.maxDoor,r.door+35);r.hp=Math.min(r.maxHp,r.hp+15)}
 if(s.talent===2)s.food+=24;
 if(s.talent===2)fx(s,r,8,-2,-1,24);
 s.ready=s.t+20000;say(s,talents[s.talent]+' · '+powers[s.talent]);return true
}
function addCat(s,r,special=false){
 const j=s.seq++,kind=(j*7+s.map*3+(s.level+1))%19,boss=special||j%11===10;
 let max=Math.ceil((15+5*s.diff+Math.max(0,s.level)*1.65+s.t*.0003+(kind%3)*3)*(boss?2:1));
 const c={j,kind,boss,max,hp:max,walk:0,pace:59+(kind%5)*4+s.diff*6,dist:r.length,slot:j%3,wind:-1,land:0,
  next:0,inside:0,ice:0,slow:0,hurt:-1000,bulk:boss?1:kind%5===1?1:0,atk:5+kind%4+s.diff+(boss?3:0)};
 r.cats.push(c)
}
function payout(s,r,n,k){
 if(r.i===s.home)s.food+=n;else r.stock+=n;
 fx(s,r,8,k,-1,n)
}
function guide(r,food){
 if(r.tiles.some(m=>m&&menu[m.id].f<5))return {slot:-1,message:''};
 const k=[6,3,7,4,0,5,1,2].find(j=>!r.tiles[j]);
 if(k===undefined)return {slot:-1,message:'点已有设施回收，腾出空格'};
 const gap=menu[0].price-food;
 return {slot:k,message:gap>0?'喷水器还差 '+gap+' 食材，等灶台产出':'点金边格建喷水器'}
}
function spawn(s){
 const w=s.wave++,rating=Math.max(0,s.level)+s.diff*2;
 const targets=s.squad.filter(x=>x.i!==s.home&&x.hp>0);
 const home=s.squad[s.home];
 if(home.hp>0&&home.cats.length<12)addCat(s,home,s.t>=s.limit-15500&&s.alarm===0);
 if(s.t>=s.limit-15500)s.alarm=1;
 if((s.t>s.limit*.52||rating>=7)&&w%3===2&&home.cats.length<12)addCat(s,home);
 if(targets.length){
  const r=targets[(w+s.map)%targets.length];if(r.cats.length<7)addCat(s,r)
 }
 s.spawn=s.t+Math.max(1920,4900-370*s.diff-120*Math.max(0,s.level)-Math.floor(s.t/30000)*460);
 if(w===0||s.alarm&&s.t-s.limit< -12000){s.warning=s.alarm?'领队猫':'猫咪';s.until=s.t+2050}
}
function strike(s,r,c){
 const door=!c.inside&&r.door>0,shield=door?'ward':'safe',key=door?'door':'hp';
 const n=Math.min(r[key]+r[shield],Math.max(1,c.atk-(door?Math.min(12,total(r,14)):0))),cut=Math.min(r[shield],n);
 r[shield]-=cut;r[key]=Math.max(0,r[key]-(n-cut));r.hit=s.t;r.hitDoor=door;
 if(cut)fx(s,r,2,door?-1:-2,c.j,cut);
 if(n>cut)fx(s,r,6,door?-1:-2,c.j,cut-n);
 if(!r.hp){
  r.cats=[];r.shots=[];
  if(r.i===s.home)finish(s,'loss','主厨体力耗尽，下一次试试早点修门');
  else if(s.mode===2)finish(s,'loss',rooms[r.i]+' 失守，记得在全图援建')
 }
}
function hit(s,r,h){
 const c=r.cats.find(e=>e.j===h.j);if(!c)return;
 const n=Math.min(c.hp,Math.max(1,h.damage-(h.f===3?0:c.bulk)));
 c.hp=Math.max(0,c.hp-n);c.hurt=s.t;
 const loc={dist:c.dist,inside:c.inside,slot:c.slot,kind:c.kind,boss:c.boss};
 fx(s,r,h.f===1?1:0,h.k,c.j,-n,loc);
 if(c.hp<=0){
  r.cats.splice(r.cats.indexOf(c),1);fx(s,r,9,h.k,c.j,0,loc);
  if(r.i===s.home){s.kills++;s.food+=3;s.damage+=n;fx(s,r,8,-1,c.j,3,loc)}
 }else if(h.f===1){
  const fresh=c.ice<=s.t;c.ice=Math.max(c.ice,s.t+700);
  if(fresh)r.tiles.forEach((m,k)=>{if(m&&menu[m.id].f===7)payout(s,r,value(m.id,m.l),k)})
 }else if(h.f===4&&c.dist>0)c.dist=Math.min(r.length,c.dist+23);
 if(h.f===0&&++r.drops%5===0)r.tiles.forEach((m,k)=>{if(m&&menu[m.id].f===6)payout(s,r,value(m.id,m.l),k)})
}
function roomStep(s,r,dt){
 if(!r.hp)return;
 if(r.i!==s.home&&s.t>=r.catch){
  r.catch=s.t+1450;r.stock+=3;
  if(r.cats.length)hit(s,r,{j:r.cats[0].j,damage:5+s.diff,f:3,k:-2});
  if(r.stock>=18&&r.door<r.maxDoor-10){r.stock-=18;r.door=Math.min(r.maxDoor,r.door+14);fx(s,r,3)}
 }
 const p=power(r),boost=total(r,11,p);
 const live=r.cats.slice().sort((a,b)=>a.dist-b.dist||a.j-b.j);
 for(let k=0;k<8;k++){
  const m=r.tiles[k];if(!m||m.ready>s.t||!usable(m,p))continue;
  const a=menu[m.id],n=value(m.id,m.l),f=a.f;
  if(!a.period)continue;
  if(f<5){
   let targets=live.filter(c=>c.dist<=r.length*.87&&c.hp>0);
   if(!targets.length)continue;
   if(f!==2)targets=targets.slice(0,1);
   for(const c of targets){
    r.shots.push({j:c.j,k,from:s.t,to:s.t+240,f,damage:n+boost});m.kick=s.t
   }
  }else if(f===5||f===8){
   if(f===8&&(s.home===r.i?s.food:r.stock)<20)continue;
   payout(s,r,n,k)
  }else if(f===10||f===13){
   const key=f===10?'door':'hp',max=f===10?r.maxDoor:r.maxHp;
   if(r[key]===max)continue;
   const real=Math.min(n,max-r[key]);r[key]+=real;fx(s,r,f===10?3:4,f===10?-1:-2,-1,real)
  }else if(f===15){
   const prev=r.ward+r.safe;r.ward=Math.min(50,r.ward+n);r.safe=Math.min(50,r.safe+n);
   if(prev!==r.ward+r.safe)fx(s,r,2,k)
  }else if(f===16){
   if(!r.cats.length)continue;
   for(const c of r.cats){c.slow=s.t+1800;c.ratio=Math.min(.65,n*.04)}
   fx(s,r,7,k)
  }
  m.ready=s.t+a.period
 }
 for(const shot of r.shots)if(shot.to<=s.t)hit(s,r,shot);
 r.shots=r.shots.filter(h=>h.to>s.t&&r.cats.some(c=>c.j===h.j));
 for(const c of r.cats){
  if(c.ice>s.t){if(c.wind>=0){c.wind+=dt;if(!c.struck)c.land+=dt;c.next+=dt}continue}
  if(c.dist>0){
   const d=Math.min(c.dist,c.pace*dt/1000*(c.slow>s.t?1-c.ratio:1));
   c.dist-=d;c.walk+=d;continue
  }
  if(c.wind<0&&(!r.door||c.inside)&&c.inside<203){
   const n=Math.min(203-c.inside,dt*c.pace/650);c.inside+=n;c.walk+=n;continue
  }
  if(c.wind<0&&s.t>=c.next&&c.ice<=s.t){
   c.struck=false;c.wind=s.t;c.land=s.t+240;c.next=s.t+1420+(c.kind%4)*120
  }
  if(s.t===c.land&&c.wind>=0){c.struck=true;if(r.door||c.inside===203)strike(s,r,c);if(!r.hp)return}
  if(c.wind>=0&&s.t>=c.wind+480)c.wind=-1
 }
}
function raidAction(s,kind){
 if(!s.raid||s.ending||s.pounce||s.escape||s.t<s.next||s.mode===3&&s.t<s.raidStep)return false;
 const r=s.squad[s.home],bite=r.door===0,skill=kind==='special';
 if(skill&&(s.energy<3||s.t<s.pet||bite))return false;
 if(kind==='rest'&&s.t<s.ready)return false;
 if(!['rest','special','paw'].includes(kind))return false;
 if(kind==='rest'){
  s.paws=Math.min(s.maxPaws,s.paws+16);s.energy=Math.min(6,s.energy+1);s.ready=s.t+4800;s.next=s.t+700;fx(s,r,4,-3)
 }else{
  if(skill){s.energy-=3;s.pet=s.t+3600}
  s.pounce={start:s.t,hit:s.t+240,end:s.t+480,skill,bite,done:false};
  s.next=s.t+(s.mode===3?840:700)
 }
 if(s.mode===3)s.raidStep=s.t+1200;
 return true
}
function raidTick(s,r){
 let h=s.pounce;
 if(h&&s.t===h.hit&&!h.done){
  h.done=true;
  if(h.bite){
   s.food++;fx(s,r,8,-3,-1,1);
   if(s.food===3){s.escape=s.t+1220;say(s,'叼到三份点心 · 撤回窗台')}
  }else{
   const type=s.avatar%5;
   const n=Math.min(r.door,h.skill?[20,28,21,23,19][type]:7+(s.avatar%4));
   r.door=Math.max(0,r.door-n);r.hit=s.t;r.hitDoor=true;fx(s,r,h.skill?6:0,-1,-1,-n);
   if(h.skill){
    if(type===0)s.incoming+=1400;
    if(type===2)s.paws=Math.min(s.maxPaws,s.paws+15);
    if(type===3){s.next=s.t+240;if(s.mode===3)s.raidStep=h.start+800}
    if(type===4)s.pet-=1800
   }else s.energy=Math.min(6,s.energy+1);
   if(!r.door){s.breach=s.t;s.next=Math.max(s.next,s.t+800);say(s,'门开了 · 再点三次取食',2300)}
  }
 }
 if(h&&s.t>=h.end)s.pounce=null;
 if(s.escape){if(s.t>=s.escape)finish(s,'won','三份点心带回窗台');return}
 if(s.t>=s.energyAt){s.energy=Math.min(6,s.energy+1);s.energyAt=s.t+2100}
 if(s.t>=s.incoming){
  s.hurt=s.t;
  const n=Math.min(s.paws,10+2*s.diff-(s.ally===0?3:0));s.paws-=n;
  fx(s,r,0,-3,-1,-n);
  s.incoming=s.t+2050-160*s.diff;
  if(s.ally===1&&r.door&&(!s.pounce||s.pounce.done)){const n=Math.min(r.door,4);r.door-=n;if(!r.door){s.breach=s.t;s.next=Math.max(s.next,s.t+800)}fx(s,r,6,-1,-1,-n)}
  if(s.ally===2){s.energy=Math.min(6,s.energy+1)}
  if(!s.paws)finish(s,'loss','被水花赶回窗台，休息可以恢复体力')
 }
 if(s.t>=s.limit)finish(s,'loss','厨房已经打烊')
}
function tick(s){
 if(s.ending&&s.t>=s.close)return;
 if(s.mode===3&&!s.ending&&s.t>=s.raidStep&&s.t>=s.next&&!s.escape)return;
 s.t+=20;
 for(const r of s.squad)r.fx=r.fx.filter(e=>e.t+720>s.t);
 if(s.ending)return;
 if(s.raid){raidTick(s,s.squad[s.home]);return}
 if(s.t>=s.harvest){
  s.harvest+=1000;if(s.t>=s.travel)s.food+=income(s.squad[s.home])
 }
 if(s.t>=s.spawn)spawn(s);
 for(const r of s.squad){roomStep(s,r,20);if(s.ending)return}
 if(s.t>=s.limit){
  const [n,goal]=task(s),ok=n>=goal;
  finish(s,ok?'won':'loss',ok?'晚餐出锅，厨房守住了':chapters[s.level][3]+' · 完成 '+n+'/'+goal)
 }
}
return {guide,menu,maps,paths,rooms,perks,groups,modes,tiers,chapters,cats,coats,pets,talents,powers,hues,outfits,value,bill,benefit,
 create,offer,order,power,spirit,raidAction,tick,task,income,clamp,routeLen}
})();
