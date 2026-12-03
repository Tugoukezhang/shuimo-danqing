"""Pure numeric comparison of existing real Canvas probe logs, no browser or media."""
import json,sys,hashlib
from pathlib import Path
D=Path(__file__).resolve().parent
read=lambda n:[json.loads(v)for v in (D/n).read_text().splitlines()]
ba,ca=read('matrix.jsonl'),read('map-status-candidate.jsonl')
assert len(ba)==len(ca)==13 and ba[0]['lock']==ca[0]['lock'] and ca[0]['candidate']
assert ca[0]['screenSHA']=='91fba397553ec41c87bfe780d9cf270a1c4d23bdbb311212d7199ad3aee8defe'
assert ca[0]['entrySHA']=='6c1c2cd4f5b3cebf24c51840eeaeec49969a0c47b2eab7d7c0ca5a46b3a25f1a'
result={'screenSHA':ca[0]['screenSHA'],'entrySHA':ca[0]['entrySHA'],'cases':[]}
def collect(row,s,offset):
    out=[];ix=[]
    g=s['geom']
    # Text trace normalized to backing width; rounded backing may be very
    # slightly wider than the 360 logical stage. Actual draw scales uniformly,
    # then translates by (fullW-360)/2. Normalize each plate identically.
    for ar in s['mapArgs']:
        l=max(5,ar['x']+4);r=min(355,ar['x']+ar['w']-4);top=max(g['top']+3,ar['y']-15);b=min(g['bottom']-4,ar['y']+ar['h']-3);width=r-l
        if width<47 or b-top<47:continue
        w=min(width,117);x=l+max(0,(width-w)/2);y=b-15
        matches=[(i,v)for i,v in enumerate(s['texts']) if v['text']==ar['status'] and abs(v['baseline']-(b-offset))<.6 and abs(v['ink'][0]-(x+4))<3]
        assert len(matches)==1,(row['map'],row['viewport'],row['safe'],s['tag'],ar['status'],matches)
        i,v=matches[0];scale=v['font']/v['fontSource'];dy=v['baseline']-(b-offset)*scale;dx=180*(1-scale)
        X,Y,W,H=dx+x*scale,dy+y*scale,w*scale,15*scale
        ink=v['ink'];lmargin=ink[0]-X;tmargin=ink[1]-Y;rmargin=X+W-ink[0]-ink[2];bmargin=Y+H-ink[1]-ink[3]
        css_y=v['font']*row['backing']['w']/360*row['canvas']['height']/row['backing']['h']
        out.append({'text':v['text'],'rect':[x,y,w,15],'cssFont':css_y,'compression':v['compression'],'margins':[lmargin,tmargin,rmargin,bmargin]});ix.append(i)
    return out,ix
for a,b in zip(ba[1:],ca[1:]):
    assert a['pass'] and b['pass'] and not a['errors'] and not b['errors']
    for k in ('map','viewport','safe','fixtureSHA','quote','canvas','backing','touches'):
        assert a[k]==b[k],(k,a['map'],a['viewport'],a['safe'])
    count=0;minGain=1e6;minMargin=1e6;minTop=1e6;minBefore=1e6;minAfter=1e6
    for x,y in zip(a['samples'],b['samples']):
        for k in ('tag','geom','mapArgs','ui','roles','coverage','selectedLandmarksVisible','paintsCount'):
            assert x.get(k)==y.get(k),(a['map'],a['viewport'],a['safe'],x['tag'],k)
        X,I=collect(a,x,4);Y,J=collect(b,y,3)
        assert I==J and len(X)==len(Y)
        assert [v for i,v in enumerate(x['texts'])if i not in I]==[v for i,v in enumerate(y['texts'])if i not in J],(a['map'],a['viewport'],a['safe'],x['tag'],'other text')
        for u,v in zip(X,Y):
            assert u['text']==v['text'] and u['rect']==v['rect']
            assert u['compression']==v['compression']==1
            gain=v['cssFont']-u['cssFont'];m=min(v['margins'])
            # Floating error from actual getTransform single-precision values
            # is not clipping; all margins must be nonnegative to 1e-4.
            assert gain>1 and m>=-1e-4,(a['map'],a['viewport'],a['safe'],x['tag'],u,v)
            count+=1;minGain=min(minGain,gain);minMargin=min(minMargin,m);minTop=min(minTop,v['margins'][1]);minBefore=min(minBefore,u['cssFont']);minAfter=min(minAfter,v['cssFont'])
    fit=a['samples'][2]['coverage'];assert fit['worldUnionVisible']==1 and fit['nodesIn']==fit['nodesCount'] and fit['stageUnion']==fit['uncoveredUnion']
    result['cases'].append(dict(map=a['map'],width=a['viewport'][0],safe=a['safe'],statusTextCount=count,minCSSBefore=minBefore,minCSSAfter=minAfter,minGain=minGain,minNormalizedMargin=minMargin,minTopMargin=minTop,allOtherCanvasTextIdentical=True,completeDrawProbeStateIdentical=True,actualTouchesIdentical=len(a['touches'])))
assert sum(x['statusTextCount']for x in result['cases'])==192
print(json.dumps(result,ensure_ascii=False,indent=2))
