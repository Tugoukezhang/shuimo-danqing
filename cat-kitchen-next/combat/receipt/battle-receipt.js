// Values-only witnesses for actual committed rule effects. The host owns all
// attacks, target selection, damage arithmetic, timers and save mutation.
const KitchenBattleReceiptV1 = (() => {
  'use strict';
  const freeze = Object.freeze;
  const point = p => p ? freeze({x:p.x,y:p.y}) : null;
  const snapshot = (room,actor) => freeze({
    hp:room.hp, door:room.door, shield:room.shield,
    barrier:room.barrier??0, valveReady:!!room.valveReady,
    food:room.food, actorHp:actor.hp
  });

  function beginContact({t,index,room,actor,nominalTarget,attackKind,worldPoint}) {
    return {t,index,room:actor.room,nominalTarget,attackKind,
      worldPoint:point(worldPoint),before:snapshot(room,actor),
      valveUsed:false,valveReduction:0,barrierAbsorbed:0,barrierJammedOff:0};
  }
  function endContact(probe,room,actor,mark,ruleDamage,activeShield=false) {
    const after=snapshot(room,actor);
    const target=probe.nominalTarget==='chef'?'hp':'door';
    const appliedDamage=Math.max(0,probe.before[target]-after[target]);
    const shieldEffect=activeShield||probe.valveReduction>0||
      probe.barrierAbsorbed>0||probe.barrierJammedOff>0;
    return freeze({
      t:probe.t,index:probe.index,room:probe.room,
      nominalTarget:probe.nominalTarget,
      actualTarget:appliedDamage>0?probe.nominalTarget:shieldEffect?'shield':null,
      legacyTarget:mark.target,attackKind:probe.attackKind,
      outcome:appliedDamage>0?'hit':shieldEffect?'blocked':'no-effect',
      before:probe.before,after,appliedDamage,ruleDamage,activeShield,
      valveUsed:probe.valveUsed,valveReduction:probe.valveReduction,
      barrierAbsorbed:probe.barrierAbsorbed,barrierJammedOff:probe.barrierJammedOff,
      fatalChef:probe.before.hp>0&&after.hp===0,
      doorBroken:probe.before.door>0&&after.door===0,
      worldPoint:probe.worldPoint
    });
  }

  function beginShot({t,actor,hpBefore}) {
    return {t,room:actor.room,hpBefore,revivedBefore:!!actor.revived,
      afterPassive:null,afterVolley:null,stunAfterVolley:null,event:null};
  }
  function endShot(probe,actor,{index,waterLevels,iceLevels,worldPoint}) {
    const event=probe.event;
    // A simultaneous passive reduction cannot be attributed to a projectile.
    // HP below zero is rule arithmetic, not additional alive HP to consume.
    const passiveDamage=Math.max(0,Math.max(0,probe.hpBefore)-Math.max(0,probe.afterPassive));
    const committedProjectileDamage=Math.max(0,Math.max(0,probe.afterPassive)-Math.max(0,probe.afterVolley));
    const revived=!probe.revivedBefore&&!!actor.revived;
    return freeze({
      t:probe.t,index,room:probe.room,worldPoint:point(worldPoint),
      hpBefore:probe.hpBefore,hpAfterPassive:probe.afterPassive,
      hpAfterVolley:probe.afterVolley,hpAfterRevive:actor.hp,
      passiveDamage,rawProjectileDamage:Math.max(0,probe.afterPassive-probe.afterVolley),
      committedProjectileDamage,miss:!!event.miss,
      freezeApplied:!!event.frozen,stunAfterVolley:probe.stunAfterVolley,
      revived,shotKilled:committedProjectileDamage>0&&probe.afterVolley<=0&&actor.hp<=0,
      actorDeadAfterRevive:actor.hp<=0,waterLevels,iceLevels,
      actualFireSlots:Array.isArray(event.slots)?freeze(event.slots.slice()):null
    });
  }
  return freeze({beginContact,endContact,beginShot,endShot});
})();
if (typeof module==='object'&&module.exports) module.exports=KitchenBattleReceiptV1;
