'use strict';
// Exact Stage7 Rules in memory. Initial traces arise from legal rule API
// purchases/attacks/guard/shield. Explicit controlled co-arrival is not a
// natural human run; no HP/door/resources are assigned.
const fs=require('node:fs'),path=require('node:path'),Module=require('node:module'),A=require('node:assert/strict'),{createHash}=require('node:crypto');
const root=path.resolve(process.argv[2]||'.'),N=path.join(root,'kitchen-next-20261203'),C=path.join(N,'restore-git-ui-8f2ad82'),G=path.join(N,'restore-git-game-22c99c9'),host=path.join(root,'R50-restored-clean/wechat/rules.js'),Old=require(host);
const read=p=>fs.readFileSync(p,'utf8'),sha=x=>createHash('sha256').update(typeof x==='string'?x:JSON.stringify(x)).digest('hex'),cp=x=>JSON.parse(JSON.stringify(x));
let text=require(path.join(C,'aid/r50-aid-adapter')).applyR50(read(host),read(path.join(C,'aid/aid-priority.js')));text=require(path.join(C,'combat/receipt/r50-receipt-adapter')).applyReceipts(text,read(path.join(C,'combat/receipt/battle-receipt.js')));text=require(path.join(G,'freeze-seal/r50-freeze-seal-adapter')).applyFreezeSeal(text,read(path.join(G,'freeze-seal/freeze-seal.js')));A.equal(sha(text),'7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9');
function load(src){const m=new Module(host,module);m.filename=host;m.paths=Module._nodeModulePaths(path.dirname(host));m._compile(src,host);return m.exports;}const R=load(text);
// Run the original R50 tests in memory against the exact candidate
// Rules module, without writing/replacing the original test or rules file.
const P=require('./repair-receipt-adapter'),V=load(P.applyRepairReceipt(text,read(path.join(__dirname,'repair-receipt.js'))));
const testFile=path.join(root,'R50-restored-clean/test.js'),old=Module._load;Module._load=function(request,parent,isMain){if(request==='./wechat/rules'&&parent?.filename===testFile)return V;return old.apply(this,arguments);};
const test=new Module(testFile,module);test.filename=testFile;test.paths=Module._nodeModulePaths(path.dirname(testFile));test._compile(read(testFile),testFile);Module._load=old;
