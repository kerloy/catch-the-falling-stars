state="start"; key("keydown","Space"); key("keyup","Space");
const dt=0.016; let t=0, maxScore=0; const seen=[];
while(t<300 && state==="playing"){
  const stars=items.filter(i=>i.type==="star"&&i.y<basket.y-10);
  const rocks=items.filter(i=>i.type==="rock"&&i.y<basket.y+20);
  let target=basket.x;
  stars.sort((a,b)=>b.y-a.y);
  for(const s of stars){
    const dist=Math.abs(s.x-basket.x), timeLeft=(basket.y-s.y)/s.speed;
    if(dist/CONFIG.basket.speed>timeLeft) continue;
    const blocked=rocks.some(r=>Math.abs(r.x-s.x)<45 && r.y>s.y-120);
    if(blocked) continue; target=s.x; break;
  }
  keys.clear();
  if(target<basket.x-4) keys.add("ArrowLeft"); else if(target>basket.x+4) keys.add("ArrowRight");
  update(dt); t+=dt;
  if(Math.floor(t)%30===0 && seen[Math.floor(t)]===undefined) seen[Math.floor(t)]=score+" pts, fall "+Math.round(currentFallSpeed())+", interval "+currentSpawnInterval().toFixed(2);
}
ok("simple bot survives over 20s (playable, not impossible)", t>20, "died at "+t.toFixed(1)+"s score "+score);
ok("bot run: survived "+t.toFixed(1)+"s, scored "+score, true);
