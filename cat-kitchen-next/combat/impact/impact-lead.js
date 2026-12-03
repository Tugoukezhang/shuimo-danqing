/* Presentation-only physical-target grouping. The rule's post-commit callback
 * supplies explicit actual and nominal targets; neither kind nor net HP is an
 * acceptable substitute. A leader never owns the other attacks' damage. */
const KitchenImpactLead = (() => {
  'use strict';
  const CONTACT_MS = 240, LIFE_MS = 560, END_MS = CONTACT_MS + LIFE_MS;
  const pointOK = p => p && Number.isFinite(p.x) && Number.isFinite(p.y);
  const targetOK = t => t === 'door' || t === 'chef';
  const finite = n => Number.isFinite(n) && n >= 0;
  const keyOf = d => d.room + ':' + d.nominalTarget;
  function valid(d) {
    return d && Number.isInteger(d.t) && Number.isInteger(d.index) && d.index >= 0 &&
      Number.isInteger(d.room) && d.room >= 0 && d.room < 4 &&
      targetOK(d.nominalTarget) && [d.nominalTarget,'shield',null].includes(d.actualTarget) &&
      finite(d.appliedDamage) && (d.appliedDamage > 0 ? d.actualTarget === d.nominalTarget : d.actualTarget !== d.nominalTarget) &&
      d.before && d.after && finite(d.before.door) && finite(d.after.door) &&
      finite(d.before.hp) && finite(d.after.hp);
  }
  // Keep only the data needed here, never mutate original marks, actors or
  // rule state. Actor is an identity pointer, not a writable snapshot.
  function normalize(actor, mark, d) {
    if (!actor || !valid(d)) return null;
    return Object.freeze({actor,mark,t:d.t,index:d.index,room:d.room,
      nominalTarget:d.nominalTarget,actualTarget:d.actualTarget,attackKind:d.attackKind,
      outcome:d.outcome,damage:d.appliedDamage,
      shieldEffect:d.actualTarget === 'shield' || d.barrierAbsorbed > 0 ||
        d.barrierJammedOff > 0 || d.valveReduction > 0,
      before:Object.freeze({door:d.before.door,hp:d.before.hp}),
      after:Object.freeze({door:d.after.door,hp:d.after.hp})});
  }
  function groupRecords(records) {
    const byTarget=new Map();
    for (const record of records) {
      // A real zero-effect attack remains a real animation but cannot claim
      // an impact highlight or representative target contact.
      if (!record.actualTarget && !record.shieldEffect) continue;
      const key=keyOf(record);
      if (!byTarget.has(key)) byTarget.set(key,{key,room:record.room,target:record.nominalTarget,
        records:[],hit:false,shield:false,damage:0,firstHit:null,lastHit:null});
      const group=byTarget.get(key);
      group.records.push(record);
      group.shield ||= record.shieldEffect;
      if (record.damage > 0 && record.actualTarget === group.target) {
        group.hit=true; group.damage+=record.damage;
        if (!group.firstHit || record.index < group.firstHit.index) group.firstHit=record;
        if (!group.lastHit || record.index > group.lastHit.index) group.lastHit=record;
      }
    }
    return [...byTarget.values()];
  }
  // Select from visible actors who actually participated at this physical
  // target in the same beat. Distance is in projected screen coordinates,
  // not world or one-axis order. Stable callback ordinal breaks exact ties.
  // Does NOT alter roots, dimensions, facing, hit records, or attack frames.
  function choose(groups, targetPoint, actorPoint, eligible=()=>true) {
    const leaders=new Map();
    for (const group of groups) {
      const q=targetPoint(group.room,group.target);
      if (!pointOK(q)) continue;
      let best=null;
      for (const record of group.records) {
        if (!eligible(record.actor,record)) continue;
        const p=actorPoint(record.actor,record);
        if (!pointOK(p)) continue;
        const dist2=(p.x-q.x)**2+(p.y-q.y)**2;
        if (!Number.isFinite(dist2)) continue;
        if (!best || dist2<best.dist2-1e-9 ||
            Math.abs(dist2-best.dist2)<=1e-9 && record.index<best.record.index)
          best={record,point:p,target:q,dist2};
      }
      if (best) leaders.set(group.key,best);
    }
    return leaders;
  }
  function create() {
    let session=null, tick=-1, entries=[], groups=[];
    const picked=new Set();
    function begin(nextSession,nextTick) {
      session=nextSession;tick=nextTick;entries=[];groups=[];picked.clear();
    }
    function receive(actor,mark,detail) {
      const r=normalize(actor,mark,detail);
      if (!r || r.t!==tick || picked.has(r.index)) return false;
      picked.add(r.index);entries.push(r);return true;
    }
    function seal() {groups=groupRecords(entries);}
    function has(current,t) {return session===current && tick===t;}
    function records(current,t) {return has(current,t)?entries.slice():[];}
    function physicalGroups(current,t) {return has(current,t)?groups:[];}
    return Object.freeze({begin,receive,seal,has,records,physicalGroups});
  }
  function pulseAge(clock) {
    return Number.isFinite(clock)&&clock>=CONTACT_MS&&clock<END_MS?(clock-CONTACT_MS)/LIFE_MS:null;
  }
  // A small damped inward recoil, bounded below original 1.1*z amplitude.
  // Zero until the actual existing orange atlas contact frame starts.
  function rebound(clock) {
    const t=(clock-CONTACT_MS)/300;
    return t>0&&t<1?Math.sin(t*Math.PI*2)*(1-t):0;
  }
  function doorDisplay(group,current,clock) {
    if (!group?.hit || group.target!=='door' || clock>=CONTACT_MS ||
        current!==group.lastHit.after.door) return current;
    return group.firstHit.before.door;
  }
  return Object.freeze({CONTACT_MS,LIFE_MS,END_MS,groupRecords,choose,create,pulseAge,rebound,doorDisplay});
})();
if (typeof module==='object' && module.exports) module.exports=KitchenImpactLead;
