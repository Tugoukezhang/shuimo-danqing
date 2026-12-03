// Independent storage boundary. No rule arithmetic, asset or prior save writes
// happen here; the host supplies the platform read/write functions.
const KitchenSaveGuardV1 = (() => {
  'use strict';
  const object = v => !!v && typeof v==='object' && !Array.isArray(v);
  const own = (v,k) => Object.prototype.hasOwnProperty.call(v,k);
  const finite = v => Number.isFinite(v) && v>=0;
  const integer = v => Number.isInteger(v);
  const states = ['seat','live','won','lost'], outcomes=['live','won','lost'];

  function validRoom(r,Rules,needFloor=false) {
    if(!object(r)||!Array.isArray(r.slots)||r.slots.length<5||r.slots.length>9)return false;
    if(!['hp','door','food','stove','shield'].every(k=>finite(r[k])))return false;
    if(r.slots.some(x=>x!==null&&(!object(x)||!own(Rules.devices,x.type)||!integer(x.level)||x.level<1||x.level>Rules.maxLevel(x.type))))return false;
    // Older legal records may omit the floor array: Rules.restore handles it.
    if(needFloor||own(r,'floor'))if(!Array.isArray(r.floor)||r.floor.length!==r.slots.length||r.floor.some(t=>!integer(t)||t<0||t>11))return false;
    return true;
  }
  function valid(value,Rules) {
    if(!object(value)||!states.includes(value.status)||!Array.isArray(value.rooms)||value.rooms.length!==4||
        !value.rooms.every(r=>validRoom(r,Rules)))return false;
    if(own(value,'record')&&!object(value.record))return false;
    for(const k of ['wins','rounds','nightWins','nightSnacks'])
      if(value.record&&own(value.record,k)&&(!Number.isSafeInteger(value.record[k])||value.record[k]<0))return false;
    if(own(value,'map')&&(!integer(value.map)||value.map<0||value.map>26))return false;
    if(value.status==='live'&&(!integer(value.player)||value.player<0||value.player>3||!Array.isArray(value.cats)))return false;
    if(own(value,'cats')&&(!Array.isArray(value.cats)||value.cats.some(c=>!object(c)||!integer(c.room)||c.room<0||c.room>3||(!Rules.cats.includes(c.kind)&&c.kind!=='跟班')||!Number.isFinite(c.hp))))return false;
    if(value.trail!=null&&!object(value.trail))return false;
    if(value.foyer!=null&&(!object(value.foyer)||!object(value.foyer.player)||!Array.isArray(value.foyer.mates)||!Array.isArray(value.foyer.owners)||value.foyer.owners.length!==4))return false;
    if(value.night!=null){
      const n=value.night;if(!object(n)||!outcomes.includes(n.result)||!Rules.cats.includes(n.kind)||!['time','hp','maxHp','food','progress'].every(k=>finite(n[k]))||
          !Array.isArray(n.shots)||!Array.isArray(n.rooms)||n.rooms.length!==4||!n.rooms.every(r=>validRoom(r,Rules,true)))return false;
      const map=n.map??value.map??0;if(!integer(map)||map<0||map>26)return false;
      const count=Rules.mapLayout(map,n.layoutVersion===2?2:1).nodes.length;
      if(!['at','next','goal'].every(k=>integer(n[k])&&n[k]>=0&&n[k]<count))return false;
    }
    if(value.raid!=null){const a=value.raid;if(!object(a)||!outcomes.includes(a.result)||!Rules.cats.includes(a.kind)||!['hp','door','food','t'].every(k=>finite(a[k])))return false;}
    return true;
  }

  function create({read,write,decode=x=>x,encode=x=>x,absent=x=>x==null,validate}) {
    let code='ok', loaded=false, protectedMode=false;
    function protect(reason='protected') { protectedMode=true; code=reason; }
    function load() {
      loaded=true;
      let raw;
      try { raw=read(); } catch { protect('read-failed');return null; }
      if(absent(raw))return null;
      try {
        const value=decode(raw);
        if(!validate(value)){protect();return null;}
        return value;
      }catch{protect();return null;}
    }
    function save(state) {
      if(!loaded||protectedMode)return false;
      try {
        const encoded=encode(state);
        if(encoded===undefined)throw Error('Cannot encode save');
        write(encoded);code='ok';return true;
      }catch{code='write-failed';return false;}
    }
    const status=()=>Object.freeze({code,protected:protectedMode});
    return Object.freeze({load,save,status,protect});
  }
  function restore(Rules,saved,protect) {
    try{return Rules.restore(saved);}
    catch{if(saved!=null&&typeof protect==='function')protect();return Rules.create();}
  }
  function message(status,compact=false) {
    switch(status?.code){
      case 'protected':return compact?'临时不保存':'旧存档异常已保留 · 本次不保存';
      case 'read-failed':return compact?'读取失败':'存档读取失败 · 本次不保存';
      case 'write-failed':return compact?'保存失败':'保存失败 · 请勿退出，稍后重试';
      default:return '';
    }
  }
  function shouldSaveNight(second,food,night) {
    return night.result!=='live'||Math.floor(night.time)!==second||night.food!==food;
  }
  return Object.freeze({valid,create,restore,message,shouldSaveNight});
})();
if(typeof module==='object'&&module.exports)module.exports=KitchenSaveGuardV1;
