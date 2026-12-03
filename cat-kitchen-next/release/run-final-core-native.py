"""Regress the exact Stage6 product core and native interface source in memory.
Host mocks are not a WeChat compiler, runtime or physical device. No product,
media, save or image is written. Original tests are read, not modified."""
from pathlib import Path
import argparse,runpy,subprocess,json
p=argparse.ArgumentParser()
p.add_argument('--base',type=Path,required=True)
p.add_argument('--checkout',type=Path,required=True)
p.add_argument('--game',type=Path,required=True)
p.add_argument('--release',type=Path,required=True)
p.add_argument('--expected-json',required=True)
p.add_argument('--prior-qa',type=Path,required=True,help='Owner-held prior test directory root')
a=p.parse_args()
base,checkout,game,release,qa=map(lambda x:x.resolve(),(a.base,a.checkout,a.game,a.release,a.prior_qa))
_,meta,parts=runpy.run_path(str(release/'assemble-release.py'))['build_sources'](base,checkout,release,game=game)
locks=json.loads(a.expected_json)
assert all(meta[k]==v for k,v in locks.items())
assert set(locks)=={'screenSHA256','rulesSHA256','entrySHA256','hostSHA256','nativeSHA256'}
print(json.dumps(meta),flush=True)
def execute(js,arg=(),value=''):
    r=subprocess.run(['node','-e',js,*map(str,arg)],input=value,text=True,capture_output=True)
    if r.returncode:print(r.stdout,r.stderr);raise ValueError('Node regression failed')
    return r.stdout
node="""const fs=require('node:fs'),path=require('node:path'),M=require('node:module');
const root=path.resolve(process.argv[1]),rp=path.join(root,'wechat/rules.js'),old=M._extensions['.js'],code=fs.readFileSync(0,'utf8');
M._extensions['.js']=(m,f)=>f===rp?m._compile(code,f):old(m,f);
try{require(path.join(root,'test.js'))}finally{M._extensions['.js']=old}"""
print(execute(node,(base,),parts['rules']))
# New deterministic resource boundary tests use controlled callbacks including hide/show.
out=subprocess.run(['node',str(release/'asset-lifecycle/native-host-probe.js'),'candidate'],input=parts['native'],text=True,capture_output=True,check=True)
r=json.loads(out.stdout)
print('Native resource scenarios',len(r['results']),[q['scenario'] for q in r['results']],flush=True)
# Earlier sound contract once allowed a call while hidden. Stage6 explicitly blocks
# such calls. Test the revised lifecycle: hide stops, hidden calls do not play,
# genuine show then next new cue resumes. Only in-memory test source is adapted.
audio=(checkout/'ui/settings-audio/native-audio-test.js').read_text()
def edit(s,a,b):
    assert s.count(a)==1,a
    return s.replace(a,b,1)
audio=edit(audio,'let env=null,hide=null;','let env=null,hide=null,show=null;')
audio=edit(audio,'onShow(){},onHide(fn){hide=fn}','onShow(fn){show=fn},onHide(fn){hide=fn}')
audio=edit(audio,"env.sound('buy');assert.deepEqual(calls.slice(-2),[['stop',0],['play',0]]);","const stopped=calls.length;env.sound('buy');assert.equal(calls.length,stopped);show();env.sound('buy');assert.deepEqual(calls.slice(-2),[['stop',0],['play',0]]);")
print('Native audio lifecycle',execute(audio,value=parts['native']))
storage=(qa/'ui-stage3/save-night/native-storage-mock.js').read_text()
# Node -e has different argv than a file; preserve actual owner base rules path.
storage=edit(storage,"process.argv[2]||'R50-restored-clean/wechat/rules.js'","process.argv[1]")
print('Native storage lifecycle',execute(storage,(base/'wechat/rules.js',),parts['native']))
quality=(game/'quality-press/native-quality.test.js').read_text()
# Quality test's inert native image stub does not represent asset loading. Stub
# its timers to avoid invoking unrelated watchdogs and hold the mock synchronous.
quality=edit(quality,'console,setTimeout,clearTimeout,requestAnimationFrame:()=>{}','console,setTimeout:()=>1,clearTimeout:()=>{},requestAnimationFrame:()=>{}')
_,_,old=runpy.run_path(str(game/'assemble-game.py'))['build_sources'](base,checkout,game)
print('Native quality preference and targets',execute(quality,value=json.dumps({'old':old['native'],'new':parts['native']})))
print('Exact Stage6 core and native mocks PASS')
