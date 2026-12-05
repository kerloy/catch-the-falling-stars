const die=()=>{ lives=1; items=[{type:"rock",x:basket.x,y:basket.y,speed:0}]; step(0.016); };
const restart=()=>{ step(1); key("keydown","Space"); key("keyup","Space"); };
localStorage.removeItem(CONFIG.storageKey); best=loadBest();
ok("best starts at 0", best===0, best);
key("keydown","Space"); key("keyup","Space");
score=12; die();
ok("best updates after game", best===12 && newBest===true, best+","+newBest);
ok("best saved to localStorage", localStorage.getItem(CONFIG.storageKey)==="12", localStorage.getItem(CONFIG.storageKey));
ok("loadBest reads it back", loadBest()===12, loadBest());
draw(); ok("game over with new best draws", true);
restart();
ok("newBest reset on restart", newBest===false, newBest);
score=5; die();
ok("lower score does not replace best", best===12 && newBest===false && localStorage.getItem(CONFIG.storageKey)==="12", best+","+newBest);
restart(); score=20; die();
ok("higher score replaces best", best===20 && localStorage.getItem(CONFIG.storageKey)==="20", best);
draw();
// storage blocked: loadBest/saveBest must not throw
const realLS=Object.getOwnPropertyDescriptor(window,"localStorage");
Object.defineProperty(window,"localStorage",{get(){throw new Error("blocked");},configurable:true});
let threw=false; try{ loadBest(); saveBest(3);}catch(e){threw=true;}
ok("storage blocked does not crash", !threw && loadBest()===0, threw);
Object.defineProperty(window,"localStorage",realLS);
// hidden tab: huge dt is capped by frame() logic
ok("maxFrameTime cap configured", CONFIG.maxFrameTime>0 && CONFIG.maxFrameTime<=0.1, CONFIG.maxFrameTime);
