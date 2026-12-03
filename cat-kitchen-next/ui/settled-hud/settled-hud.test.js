const assert=require('node:assert/strict');
const test=require('node:test');
const {summary}=require('./settled-hud.js');
const live={status:'live',t:30,player:0,rooms:[{door:25,hp:10}]};
test('no settled HUD while live, paused, preparing or title',()=>{
  assert.equal(summary('workshop',live),null);
  assert.equal(summary('ending',live),null);
  assert.equal(summary('title',{...live,status:'lost'}),null);
});
test('true committed terminal values including zero, own room only',()=>{
  const s={status:'lost',t:51,player:1,rooms:[{door:90,hp:65},{door:0,hp:0}],credited:true};
  const before=JSON.stringify(s);const v=summary('ending',s);
  assert.equal(v.title,'厨房失守');assert.equal(v.detail,'房门 0/90 · 主厨 0/65');
  assert.equal(v.elapsed,'51秒');assert.equal(v.record,'已结算');assert.ok(Object.isFrozen(v));assert.equal(JSON.stringify(s),before);
});
test('migration health comes from real migrating chef, not room',()=>{
  const s={...live,status:'won',credited:true,trail:{travel:{hp:8}}};
  assert.equal(summary('ending',s,true).detail,'迁灶主厨 8/65');
  assert.equal(summary('ending',s,true).title,'守灶成功');
});
test('uncredited abnormal result does not falsely claim credit',()=>{
  assert.equal(summary('ending',{...live,status:'lost'}).record,'本局结束');
});
