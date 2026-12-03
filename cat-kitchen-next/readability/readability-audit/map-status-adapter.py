"""Exact Stage8 independent map-status text-only variant; no new runtime module."""
import hashlib,json
BASE='cac63b638232446a222f5ea40df67808646115359d0267b98820f961fe5ff03b'
def adapt_screen(base_screen,module_source,expectedSHA=BASE):
    assert hashlib.sha256(base_screen.encode()).hexdigest()==expectedSHA
    m=json.loads(module_source)
    a="fitText(x2+4,b-4,status,w2-8,10,'#f1e3c3',650);"
    b="fitText(x2+4,b-3,status,w2-8,12,'#f1e3c3',650);"
    assert m['before']==a and m['after']==b and base_screen.count(a)==1
    return base_screen.replace(a,b,1)
