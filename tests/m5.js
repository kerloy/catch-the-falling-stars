ok("starts on start screen", state==="start", state);
const bx=basket.x; key("keydown","ArrowRight"); step(0.5); key("keyup","ArrowRight");
ok("basket does not move on start screen", basket.x===bx, basket.x);
step(5); ok("no items spawn on start screen", items.length===0, items.length);
draw(); ok("start screen draws", true);
key("keydown","Space"); key("keyup","Space");
ok("Space starts the game", state==="playing", state);
key("keydown","Space"); key("keyup","Space");
ok("Space while playing does nothing", state==="playing" && score===0, state);
// play a bit then die
step(0.05,40); score=7; lives=1; items=[{type:"rock",x:basket.x,y:basket.y,speed:0}]; step(0.016);
ok("dies -> game over", state==="gameover", state);
draw(); ok("game over screen draws", true);
key("keydown","Enter"); key("keyup","Enter");
ok("restart blocked during restartDelay", state==="gameover", state);
step(0.1,10);
ok("held key (repeat) doesn't restart", (window.dispatchEvent(new KeyboardEvent("keydown",{code:"Space",repeat:true,cancelable:true})), state==="gameover"), state);
key("keyup","Space");
key("keydown","Enter"); key("keyup","Enter");
ok("Enter restarts after the delay", state==="playing", state);
ok("restart fully resets", score===0 && lives===CONFIG.startingLives && items.length===0 && basket.x===CONFIG.canvas.width/2 && spawnTimer===0, JSON.stringify({score,lives,n:items.length,x:basket.x}));
// repeat several cycles
for(let c=0;c<3;c++){ lives=1; items=[{type:"rock",x:basket.x,y:basket.y,speed:0}]; step(0.016); step(1); key("keydown","Space"); key("keyup","Space"); }
ok("repeated die/restart cycles work", state==="playing" && lives===CONFIG.startingLives && score===0, state+","+lives);
