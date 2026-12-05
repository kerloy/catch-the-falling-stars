state="playing";
ok("no items at start", items.length===0, items.length);
step(CONFIG.items.startSpawnInterval+0.01);
ok("first item spawns after interval", items.length===1, items.length);
items=[]; spawnItem(); ok("spawns above the screen", items[0].y < 0, items[0].y); items=[items[0]];
const it=items[0], y0=it.y; step(0.1);
ok("items fall by speed*dt", Math.abs(it.y-(y0+CONFIG.items.startFallSpeed*0.1))<1e-6, it.y);
// ratio of rocks over many spawns
items=[]; let rocks=0,stars=0;
for(let i=0;i<2000;i++){spawnItem();}
items.forEach(i=>i.type==="rock"?rocks++:stars++);
const frac=rocks/2000;
ok("rock ratio close to CONFIG.rockChance", Math.abs(frac-CONFIG.items.rockChance)<0.05, frac);
ok("spawn x always on screen", items.every(i=>i.x>=CONFIG.items.size/2 && i.x<=CONFIG.canvas.width-CONFIG.items.size/2), "out of bounds");
// cleanup
items=[]; spawnTimer=0;
step(0.1,600); // 60 seconds
const maxOnScreen=Math.ceil((CONFIG.canvas.height+CONFIG.items.size)/CONFIG.items.startFallSpeed/CONFIG.items.startSpawnInterval)+2;
ok("item list stays bounded", items.length<=maxOnScreen, items.length+" > "+maxOnScreen);
items=[];for(let i=0;i<200;i++)spawnItem(); ok("both types appear", items.some(i=>i.type==="rock")&&items.some(i=>i.type==="star"), "one type missing");
draw(); ok("draw ok", true);
