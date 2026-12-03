"""Compare independent numeric route logs. No source/media reads or writes."""
from pathlib import Path
import argparse,json,hashlib
p=argparse.ArgumentParser();p.add_argument('baseline',type=Path);p.add_argument('candidate',type=Path);a=p.parse_args()
def load(path):
 data=path.read_bytes();rows=[json.loads(s) for s in data.splitlines()];assert len(rows)==2 and rows[1]['kind']=='case';return rows,hashlib.sha256(data).hexdigest()
(b,bs),(c,cs)=load(a.baseline),load(a.candidate);old,new=b[1],c[1]
assert old['viewport']==new['viewport'] and old['map']==new['map'] and old['safe']==new['safe'];assert all(b[0]['lock'][k]==c[0]['lock'][k] for k in ('rulesSHA256','hostSHA256','nativeSHA256'))
oldSamples={v['tag']:v for v in old['samples']};newSamples={v['tag']:v for v in new['samples']};assert oldSamples.keys()==newSamples.keys(),(oldSamples.keys(),newSamples.keys())
shots=[]
for tag,v in oldSamples.items():
 w=newSamples[tag];u0,u1=v['ui'],w['ui'];fields=('page','room','status','map','player','t','clock','sceneTop','sceneBottom','scenePaused','lobbyMenu','feedback','guide','prep','trail','rooms','targets');dif=[f for f in fields if u0.get(f)!=u1.get(f)]
 shots.append({'tag':tag,'rawSHAEqual':v['rawSHA']==w['rawSHA'],'stateEqual':v['stateCheck']==w['stateCheck'],'uiDifferent':dif,'worldEqual':v.get('world')==w.get('world'),'cookEqual':v.get('cook')==w.get('cook'),'labelsEqual':v['labels']==w['labels']})
r={'viewport':new['viewport'],'map':new['map'],'baselineLogSHA':bs,'candidateLogSHA':cs,'bothPassed':old['pass'] and new['pass'],'touchCountEqual':old.get('trustedUps')==new.get('trustedUps'),'actionTargetsEqual':old['actions']==new['actions'],'canvasEqual':old['canvas']==new['canvas'],'savedCheckEqual':old.get('savedCheck')==new.get('savedCheck'),'terminalCheckEqual':old.get('terminalCheck')==new.get('terminalCheck'),'checkpoints':shots,'rawEqualCount':sum(s['rawSHAEqual'] for s in shots),'stateEqualCount':sum(s['stateEqual'] for s in shots),'targetAndGeometryEqualCount':sum('targets' not in s['uiDifferent'] and s['worldEqual'] and s['cookEqual'] for s in shots)}
print(json.dumps(r,ensure_ascii=False,separators=(',',':')))
