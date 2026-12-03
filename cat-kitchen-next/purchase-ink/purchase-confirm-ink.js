/* Only the existing build confirmation CTA. Explicit shortage text stays.
 * Dark warm-green active, muted warm-brown disabled, same button geometry. */
const KitchenPurchaseConfirmInk=(()=>{
 const ready=Object.freeze({bg:'#3d573f',fg:'#fff3d7',line:'#c6c487'});
 const blocked=Object.freeze({bg:'#55483a',fg:'#f1dcb9',line:'#8d775f'});
 return Object.freeze({forState:disabled=>disabled?blocked:ready});
})();
