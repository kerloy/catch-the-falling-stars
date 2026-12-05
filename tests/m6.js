state="playing";
const D=CONFIG.difficulty, I=CONFIG.items;
score=0;
ok("score 0 uses start values", currentFallSpeed()===I.startFallSpeed && currentSpawnInterval()===I.startSpawnInterval, currentFallSpeed()+","+currentSpawnInterval());
score=30;
ok("fall speed increases with score", currentFallSpeed()>I.startFallSpeed, currentFallSpeed());
ok("spawn interval shrinks with score", currentSpawnInterval()<I.startSpawnInterval, currentSpawnInterval());
score=100000;
ok("fall speed capped", currentFallSpeed()===D.maxFallSpeed, currentFallSpeed());
ok("spawn interval floored", currentSpawnInterval()===D.minSpawnInterval, currentSpawnInterval());
score=0; items=[]; spawnItem(); const s0=items[0].speed;
score=40; items=[]; spawnItem(); const s40=items[0].speed;
ok("new items spawn faster at higher score", s40>s0, s0+" vs "+s40);
// actual spawn rate over 10s of play
state="playing"; lives=999; items=[]; spawnTimer=0; basket.x=-9999;
let n0=0; score=0; for(let t=0;t<200;t++){const b=items.length; update(0.05); }
score=0;
function count(sc){ state="playing"; lives=999; score=sc; items=[]; spawnTimer=0; let c=0, prev=0; for(let t=0;t<200;t++){ const before=items.length; update(0.05); score=sc; if(items.length>before) c++; /* approximate */ } return c; }
// count via spawn calls instead (items may leave screen): wrap spawnItem
let spawned=0; const orig=spawnItem; spawnItem=function(){spawned++;orig();};
function rate(sc){ spawned=0; state="playing"; lives=999; score=sc; items=[]; spawnTimer=0; for(let t=0;t<200;t++){ update(0.05); score=sc; lives=999;} return spawned; }
const lo=rate(0), hi=rate(40);
ok("more items spawn per 10s at higher score", hi>lo, lo+" vs "+hi);
