"""Independent host script link; never writes raw host or asset data."""
import hashlib

def adapt_host(base_host,module_source,expected_sha="70d902fdb745b0a5f9c6cdb092fca52fe9e0f4ef49479030eb92c3bcef203fe8"):
    if hashlib.sha256(base_host.encode()).hexdigest()!=expected_sha:raise ValueError("safe-area host source hash mismatch")
    def one(old,new):
        nonlocal base_host
        if base_host.count(old)!=1:raise ValueError('safe-area host anchor mismatch: '+old)
        base_host=base_host.replace(old,new,1)
    one("const board=document.querySelector('canvas'),key='kitchen-room-v1';","KitchenH5SafeArea.install(document);\nconst board=document.querySelector('canvas'),key='kitchen-room-v1';")
    one("resizeBoard();window.addEventListener('resize',resizeBoard);","resizeBoard();")
    one('const pointers=new Set();let pointerBlocked=false;', '''const pointers=new Set();let pointerBlocked=false;
let safeBox=KitchenH5SafeArea.box(board);
function refreshSafeArea(){
 const next=KitchenH5SafeArea.box(board),moving=KitchenH5SafeArea.changed(safeBox,next);
 const d=KitchenQualityPress.backingRatio(Math.min(devicePixelRatio||1,3),qualityPreference4.get()),size=board.width!==Math.round(next[2]*d)||board.height!==Math.round(next[3]*d);
 if(!moving&&!size)return;
 safeBox=next;if(pointers.size){game.pointerCancel();pointerBlocked=true;}
 if(size)resizeBoard();
}
window.addEventListener('resize',refreshSafeArea);
if(typeof ResizeObserver==='function')new ResizeObserver(refreshSafeArea).observe(board);''')
    for event in ('down','move','up'):
        anchor='board.onpointer'+event+'=e=>{'
        one(anchor,anchor+'refreshSafeArea();')
    return module_source+'\n'+base_host
