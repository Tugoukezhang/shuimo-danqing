"""Compare exact locked baseline/candidate numerical logs; no art/media."""
from pathlib import Path
import json,hashlib,math
D=Path(__file__).resolve().parent
def load(p):return list(map(json.loads,p.read_text().splitlines()))
a,b=map(load,[D/'night-baseline-matrix.jsonl',D/'night-candidate-matrix.jsonl'])
assert a[0]['actualScreen']=='cac63b638232446a222f5ea40df67808646115359d0267b98820f961fe5ff03b'
assert b[0]['actualScreen']=='b6cf76a9de156cc36f7bd40dac1fe20c74c9a4bea6da1340ccc09e8e08468886'
def point_inside(p,r):return r[0]<=p['x']<=r[0]+r[2] and r[1]<=p['y']<=r[1]+r[3]
def rect_inside(p,r):return r[0]-.1<=p[0] and r[1]-.1<=p[1] and p[0]+p[2]<=r[0]+r[2]+.1 and p[1]+p[3]<=r[1]+r[3]+.1
rows=[]
for x,y in zip(a[1:],b[1:]):
 assert x['viewport']==y['viewport'] and x['map']==y['map'] and x['insets']==y['insets']
 assert x['pass'] and y['pass'] and x['trustedTouches']==y['trustedTouches']==24
 assert x['safeComputed']==y['safeComputed'] and x['canvas']==y['canvas']
 assert x['quickActual']['afterHide']==y['quickActual']['afterHide'] and x['winRecord']==y['winRecord']
 assert x['liveInitial']['stateSHA']==y['liveInitial']['stateSHA'] and x['liveFit']['stateSHA']==y['liveFit']['stateSHA']
 assert [q['rawSHA'] for q in x['samples']]==[q['rawSHA'] for q in y['samples']]
 assert [q['rawSHA'] for q in x['retreat']]==[q['rawSHA'] for q in y['retreat']]
 prim=lambda r:[c for c in r['liveFit']['controls'] if c.get('kind')=='nightAction']
 assert len(prim(x))==len(prim(y))==5 and all(c['registered'] and not c['below44'] for c in prim(y))
 q0,q1=x['samples'][0],y['samples'][0];n0,n1=x['samples'][3],y['samples'][3];r0,r1=x['samples'][-2],y['samples'][-2]
 assert math.isclose(q0['roomCoverage'],q1['roomCoverage'],abs_tol=1e-9) and math.isclose(r0['roomCoverage'],r1['roomCoverage'],abs_tol=1e-9)
 assert all(math.isclose(k['z'],v['z'],abs_tol=1e-9) for k,v in [(q0,q1),(n0,n1),(r0,r1)])
 clip=r1['clip'];live=[z for z in y['retreat'] if z['result']=='live'];assert all(point_inside(z,clip) for z in r1['nodes'])
 assert all(point_inside(z['foot'],clip) and point_inside(z['exit'],clip) and (not z['body'] or rect_inside(z['body'],clip)) for z in live)
 assert y['maxBodyRail']==y['railExitFrames']==y['railFootFrames']==y['maxGateToast']==y['toastExitFrames']==0
 rows.append({'viewport':y['viewport'],'map':y['map'],'safeInsets':y['insets'],'primaryMinCss':[min(min(c['css'][2:]) for c in prim(r)) for r in (x,y)],'fitCoverage':[q0['roomCoverage'],q1['roomCoverage']],'nearCoverage':[n0['roomCoverage'],n1['roomCoverage']],'clipHeight':[q0['clip'][3],q1['clip'][3]],'fitZ':[q0['z'],q1['z']],'nearZ':[n0['z'],n1['z']],'rawSamples':len(y['samples']),'rawRetreat':len(y['retreat']),'liveRetreat':len(live),'trustedTouches':y['trustedTouches']})
assert len(rows)==6
print(json.dumps({'pass':True,'cases':rows,'mainSameRaw':sum(r['rawSamples'] for r in rows),'retreatSameRaw':sum(r['rawRetreat'] for r in rows),'liveRetreatGeometry':sum(r['liveRetreat'] for r in rows),'candidateTrustedTouches':sum(r['trustedTouches'] for r in rows)},ensure_ascii=False,indent=2))
