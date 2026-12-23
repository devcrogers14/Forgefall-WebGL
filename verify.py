"""Pass 10 offline smoke test. Install Playwright and its Chromium build first.
Runs locally in an isolated context and never modifies a real save.
Use --full to additionally simulate a six-floor run with each hero on seed 857.
"""
import os, sys
from playwright.sync_api import sync_playwright
from pathlib import Path
game=(Path(__file__).resolve().parent/'Forgefall.html').as_uri()
errors=[]
def problem(m): errors.append(str(m));print('ERR',str(m)[:310])
def launch(pw):
 return pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
def page(b,opt='',w=1100,h=790,touch=False,scale=1,live=False):
 t=b.new_page(viewport={'width':w,'height':h},has_touch=touch,is_mobile=touch,device_scale_factor=scale)
 t.on('pageerror',problem)
 t.on('console',lambda m:problem(m.text) if m.type=='error' or 'GL_INVALID' in m.text else None)
 t.set_default_timeout(30000)
 t.add_init_script(('' if live else 'window.requestAnimationFrame=fn=>0;')+"""window.uploads=0;window.geometry=0;
 for(const k of ['bufferData','bufferSubData']){
 const proto=WebGLRenderingContext.prototype,orig=proto[k];
 proto[k]=function(...args){
 const d=args[k==='bufferData'?1:2];
 if(d instanceof Float32Array){if(k==='bufferData')geometry++;uploads++;
 for(let i=0;i<d.length;i++)if(!Number.isFinite(d[i]))throw Error('non-finite '+k+' at '+i+' '+d.slice(i-6,i+9))}return orig.apply(this,args)}}
 """+opt)
 t.goto(game,wait_until="domcontentloaded")
 return t
maps = r"""N=>{
 start('knight',false,7);
 let edges=0,vaults=0,walks=0,nspawn=0,locked=0;
 for(let i=1;i<=N;i++){
  const ok=(c,m)=>{if(!c)throw Error(i+': '+m)};
  rooms=generate(i);p.relic=false;
  let all=Object.values(rooms),q=[rooms['0,0']],boss=all.find(r=>r.kind==='boss');
  for(let r of q)for(let d of doors){
   let n=at(r.x+d.dx,r.y+d.dy);
   if(n&&!q.includes(n)&&n!==boss)q.push(n)
  }
  ok(q.length===19&&all.length===20&&boss&&[1,2].every(n=>q.find(r=>r.kind==='relic'&&r.sigil===n)),'connectivity');
  const extras=q.filter(r=>houses[r.kind]);ok(extras.length===4&&new Set(extras.map(r=>r.kind)).size===4&&extras.filter(r=>r.clear).length===2,'rooms');
  ok(q.filter(r=>r.crack).length===2,'need two vaults');
  for(let r of q.filter(r=>r.crack)){
   const d=r.crack; r.clear=true;
   enterRoom(r.x,r.y,d.x-24*d.dx,d.y-24*d.dy);
   ok(!next(d),'occupied');
   p.dash=vaults%2?.13:0;
   if(!p.dash)fire(p,Math.atan2(d.dy,d.dx),490,false);
   vaultDoor();
   ok(doorOpen(d)&&next(d).kind==='vault','sealed');vaults++;
  }
  all=Object.values(rooms);
  for(const r of all)for(let d of doors){
   let n=at(r.x+d.dx,r.y+d.dy);if(!n)continue;
   edges++;
   if(n===boss)locked++;
   ok(at(n.x-d.dx,n.y-d.dy)===r,'no return');
   if(i<=250){
    const was=n.clear;
    enterRoom(n.x,n.y,480-370*d.dx,300-190*d.dy);
    for(let e of enemies){nspawn++;ok(dist(p,e)>=148&&doors.every(g=>dist(e,g)>102),'unsafe spawn')}
    const cleared=r.clear;r.clear=true;
    enterRoom(r.x,r.y,d.x-54*d.dx,d.y-54*d.dy);
    p.relic=false;
    if(n===boss)ok(!doorOpen(d),'early Warden');
    p.relic=true;
    ok(doorOpen(d),'door locked');
    keys={[d.dx?d.dx>0?'d':'a':d.dy>0?'s':'w']:true};
    for(let j=0;j<40&&room===r;j++)step(1/120);
    ok(room===n&&mode==='play','trapped '+r.kind+' to '+n.kind+' '+JSON.stringify(d));
    r.clear=cleared; n.clear=was;keys={};walks++
   }
  }
  ok(doors.some(d=>at(boss.x+d.dx,boss.y+d.dy)),'isolated Warden')
 }
 return {N,edges,walks,vaults,nspawn,locked}
}
"""

checks = r"""()=>{
 const ok=(s,m)=>{if(!s)throw Error(m)},paint=()=>{hud();render();ffDrawFx();ok(!gl.getError(),'GL')},tick=n=>{for(let i=0;i<n&&mode==='play'&&!paused;i++)step(1/120)},go=k=>{const r=Object.values(rooms).find(r=>r.kind===k);enterRoom(r.x,r.y,480,420);return r};
 ok(!available('smith')&&available('knight')&&available('mage'),'starters');
 const old={...blank};old.coins=310;
 let imported=parseSave(JSON.stringify({game:'Forgefall',version:9,profile:old}));ok((imported.profile.legacy&8)&&imported.profile.coins===310,'merged save');
 start('knight',false,857);
 let a=pin;ok(a.ffRecruit==='smith','smith marked');enterRoom(a.x,a.y,480,300);
 a.clear=true;enemies=[];hud();$('trade').click();ok(mode==='prize','recruit trigger');screen.querySelector('[data-ffrecruit]').click();ok(available('smith')&&runCoins===15,'smith joins');
 start('knight',false,857);p.weapon={id:0,rank:0};hud();$('swapGear').click();ok(ffSlot===1,'mobile swap');
 for(let id=0;id<6;id++)for(let rank=0;rank<3;rank++){
  p.weapon={id,rank};p.salvos=0;
  for(let n=0;n<6;n++){bullets=[];volley(0,1);ok(bullets.length&&bullets.every(b=>b.damage>0&&Number.isFinite(b.vx)),'empty shot '+id)}
  paint()
 }
 swapGear();p.weapon=null;bullets=[];p.stamina=0;dash=true;tick(1);ok(!p.dash,'no stamina');tick(110);p.dashcd=.075;dash=true;tick(11);ok(p.dash>0,'buffer');
 start('knight',false,857);let foe=prime({x:270,y:170,hp:20,maxHp:20,phase:0},[]);Object.assign(foe,{x:545,y:300,spawn:0});enemies=[foe];
 strike(Math.PI,2,false,false);ok(foe.hp===20,'rear arc');strike(0,2,false,false);ok(foe.hp<20,'strike');
 Object.assign(foe,{bulwark:true,nx:-1,ny:0,open:0,plates:3});ok(shielded(foe,1,0,false)&&!shielded(foe,-1,0,false),'shield');
 chill(foe);ignite(foe);ok(waves.some(q=>q.damage===3.2),'shatter');paint();
 ffBombs=[{sx:530,sy:300,tx:480,ty:300,t:.3,dur:1}];ok(!ffDeflectBomb(ffBombs[0],500,300,80),'early bomb');
 ffBombs[0].t=.62;ok(ffDeflectBomb(ffBombs[0],500,300,80)&&!ffDeflectBomb(ffBombs[0],500,300,80),'parry');
 start('mage',false,857);let f=go('forge'),sl=enemies.find(e=>e.slime);ok(sl,'slime');sl.spawn=0;hit(sl,20);ok(enemies.filter(e=>e.slime===1).length===2,'split');paint();
 for(let k of ['knight','smith','mage','bones','mara','flint']){
  profile.legacy=15;start(k,false,857);
  for(let i=0;i<32;i++){
   pick();ok(draft.length===3&&draft.every(v=>!(meleeStyle()?ranged:blades).includes(v)),'pool '+k);equip(draft[0]);
   if(pendingMod)equip(pendingMod,p.mods[0]);ok(mode==='play'&&p.mods.length<=8&&p.hp<=p.max,'swap');
  }
  pause();ok(!!screen.querySelector('.glyph'),'icons');pause();paint()
 }
 start('mage',false,857);
 let gate=go('boss');tick(240);paint();enemies=[];tick(1);ok(ffPortal,'portal');go('entry');go('boss');ok(ffPortal,'portal persists');
 p.x=480;p.y=320;hud();$('trade').click();ok(ffFloor===2,'descend');
 ffDescendFloor(1,3);go('boss');enemies=[];tick(180);ok(ffStageChoice&&mode==='prize','stage break');
 window.dispatchEvent(new KeyboardEvent('keydown',{key:'Escape'}));ok(mode==='prize','cannot cancel');
 screen.querySelector('[data-ffdescend]').click();ok(ffStage===2&&ffFloor===1,'stage 2');
 for(let stage=1;stage<=2;stage++)for(let floor=1;floor<=3;floor++){
  ffDescendFloor(stage,floor);go('boss');let e=enemies[0];e.hp=e.maxHp*.43;lowMotion=floor===1;
  for(let i=0;i<10;i++){tick(56);paint()}
  ok(ffFloor===floor&&Number.isFinite(e.x)&&Number.isFinite(e.y),'boss timer')
 }
 ok(roomTitle(room)==='Frost Warden','HUD');
 profile.marks=63;start('mage',false,857,0,true);ffDescendFloor(1,3);go('boss');enemies=[];tick(1);ok(enemies[0].king,'Hollow King');tick(360);paint();enemies=[];tick(165);ok(mode==='end'&&crowned('mage'),'crown');
 start('knight',false,857,20261223);go('boss');ok(!enemies[0].captain,'daily');enemies=[];tick(165);ok(mode==='end','daily exit');
 ok(parseSave(saveCode()).profile.crowns===profile.crowns,'transfer');
 return ['PASS',uploads,gl.getError()]
}
"""

pilot = r"""({hero,route,trial})=>{
let held=[],log=[],where='',taken=[],shots=0,ticks=0,prior=0,frames=0,report=()=>[+clock.toFixed(1),rx,ry,p.hp,enemies.length,p.relic];
function press(seq){
 for(let key of held)if(!seq.includes(key))window.dispatchEvent(new KeyboardEvent('keyup',{key}));
 for(let key of seq)if(!held.includes(key))window.dispatchEvent(new KeyboardEvent('keydown',{key}));
 held=seq
}

 profile.ffGuideDone=true;profile.legacy=15;menu();roster({code:trial});document.querySelector('[data-class="'+hero+'"]').click();
 const gates=[];let lastGate='';
 if(mode!=='play')return 'locked';
for(let i=0;i<10500;i++){
 if(mode==='end')break;
 if(mode==='prize'){press([]);document.querySelector('[data-ffdescend],[data-leave]').click();continue}
 if(room.kind==='boss'&&lastGate!==ffFloorTag()){lastGate=ffFloorTag();gates.push([lastGate,roomTitle(room),...report()])}
 if(ffPortal){press([]);let ax=ffPortal.x-p.x,ay=ffPortal.y-p.y,h=[];if(Math.abs(ax)>7)h.push(ax>0?'d':'a');if(Math.abs(ay)>7)h.push(ay>0?'s':'w');press(h);for(let j=0;j<10;j++)step(1/120);press([]);continue}
 
 if(mode==='weapon'){press([]);document.querySelector(p.weapon?'[data-scrap]':'[data-arm]').click();if(ffSlot)swapGear();continue}
 if(mode==='trade'){press([]);document.querySelector('[data-leave]').click();continue}
 if(mode==='pick'){press([]);if(p.mods.length>=8){screen.querySelector('[data-pass]').click();continue}let list=[...screen.querySelectorAll('[data-pick]')];let choice=list.find(x=>['field','guard','drain','spring','fuse','heavy','echoCut','squall'].includes(x.dataset.pick))||list[1];taken.push(choice.dataset.pick);choice.click();continue}
 let here=[ffFloorTag(),rx,ry,enemies.length].join();if(where!==here){log.push(report());where=here;frames++}
 let k=[],move=(x,y,range=11)=>{if(Math.abs(x-p.x)>range)k.push(x>p.x?'d':'a');if(Math.abs(y-p.y)>range)k.push(y>p.y?'s':'w')};
 if(!enemies.length&&!room.clear){}else if(!enemies.length){
 let q=[[room,[]]],seen=new Set([room]),path;
 for(const [r,steps] of q){
 if(!r.taken&&r.kind===(p.relic?'boss':'relic')){path=steps;break}
 for(const d of doors){let b=at(r.x+d.dx,r.y+d.dy);if(!b||seen.has(b)||b.kind==='boss'&&!p.relic)continue;seen.add(b);q.push([b,[...steps,d]])}}
 let [tx,ty]=path.length?[path[0].x,path[0].y]:[480,300];
 if(path.length&&path[0].dx&&Math.abs(p.y-300)>20)move(p.x,300);else if(path.length&&path[0].dy&&Math.abs(p.x-480)>20)move(480,p.y);else move(tx,ty,6)
 }else{
 let target=[...enemies].sort((a,b)=>dist(p,a)-dist(p,b))[0];
 if(p.heat===100) k.push('q');
 let x=target.x-p.x,y=target.y-p.y,d=Math.hypot(x,y),s=hero==='smith',a=Math.round(Math.atan2(y,x)*4/Math.PI)*Math.PI/4;
 let dx=Math.cos(a),dy=Math.sin(a);
 if(Math.abs(dx)>.3)k.push(dx>0?'ArrowRight':'ArrowLeft');
 if(Math.abs(dy)>.3)k.push(dy>0?'ArrowDown':'ArrowUp');
 let gap=meleeStyle()?77:target.boss?218:165;
 let incoming=bullets.find(b=>b.bad&&Math.hypot(b.x+b.vx*.18-p.x,b.y+b.vy*.18-p.y)<28);
 if(incoming||d<(meleeStyle()?52:78)||target.windup<.2&&target.windup>0){
 let side=p.y>300?-1:1;
 if(Math.abs(dx)>.6)k.push(side<0?'w':'s');else k.push(p.x>480?'a':'d');
 if(!p.dashcd)k.push(' ')
 }else move(target.x-dx*gap,target.y-dy*gap,13)
 }
 press(k);
 for(let n=0;n<12&&mode==='play';n++){let cd=p.cd;step(1/120);if(p.cd>cd)shots++}
}
press([]);hud();render();ffDrawFx();return [mode,report(),gates,gl.getError(),taken,room.kind,log.slice(-2)]
}
"""


def run():
 with sync_playwright() as pw:
  browser=launch(pw)
  view=page(browser)
  print('Progression and combat',view.evaluate(checks))
  view.close()
  view=page(browser)
  print('Map checks',view.evaluate(maps,5000))
  view.close()
  if '--full' in sys.argv:
   view=page(browser,"let zseed=779;Math.random=()=>((zseed=(Math.imul(zseed,1664525)+1013904223)>>>0)/4294967296)")
   for hero in ['mage','knight','smith','bones','mara','flint']:
    state,stats,gates,glError,kit,room,log=view.evaluate(pilot,dict(hero=hero,route='',trial=857))
    print(hero,state,stats,'floors',len(gates))
    if state!='end' or stats[3]<1 or glError or len(gates)!=6:
     raise AssertionError((hero,gates,room,log))
   view.close()
  browser.close()
 if errors:
  raise RuntimeError(errors)

if __name__=='__main__':
 run()
