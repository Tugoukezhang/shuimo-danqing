// Runs the owner's own R50 core regression against the exact composed rules.
// No source file changes; only the in-memory CommonJS loader for rules is replaced.
const fs = require('node:fs');
const path = require('node:path');
const Module = require('node:module');
const crypto = require('node:crypto');
if (process.argv.length !== 4) throw new Error('Usage: node run-original-core.js /path/to/R50 /path/to/cat-kitchen-next');
const root = path.resolve(process.argv[2]), checkout = path.resolve(process.argv[3]);
const sourcePath = path.join(root,'wechat/rules.js');
const original = fs.readFileSync(sourcePath,'utf8');
const aidDir = path.join(checkout,'aid'), receiptDir = path.join(checkout,'combat/receipt');
const aided = require(path.join(aidDir,'r50-aid-adapter.js')).applyR50(original,fs.readFileSync(path.join(aidDir,'aid-priority.js'),'utf8'));
const current = require(path.join(receiptDir,'r50-receipt-adapter.js')).applyReceipts(aided,fs.readFileSync(path.join(receiptDir,'battle-receipt.js'),'utf8'));
const hash = crypto.createHash('sha256').update(current).digest('hex');
if (hash !== 'a93153ecd1dfaeeec048f2a91d7c8b82a37f535b30387216c59dfeacb74f3ff5') throw new Error('Composed rules do not match fixed checkpoint: '+hash);
const previous = Module._extensions['.js'];
Module._extensions['.js'] = (m,f) => f === sourcePath ? m._compile(current,f) : previous(m,f);
try { require(path.join(root,'test.js')); } finally { Module._extensions['.js'] = previous; }
