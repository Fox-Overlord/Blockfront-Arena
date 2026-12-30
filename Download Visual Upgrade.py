"""Upgrade Blockfront Arena V2 visuals without changing its server or gameplay.
Place next to the extracted index.html and run: python upgrade_visuals.py
"""
from pathlib import Path
p=Path('index.html')
if not p.exists():
    raise SystemExit('Place this script beside index.html from blockfront-v2.zip')
s=p.read_text(encoding='utf-8')
if 'function render(t)' not in s:
    raise SystemExit('This does not look like Blockfront Arena V2.')
if 'function drawCharacter(' in s:
    raise SystemExit('Visual upgrade already installed.')
helpers=r'''
function polygon(points,fill){ctx.fillStyle=fill;ctx.beginPath();ctx.moveTo(points[0][0],points[0][1]);for(let i=1;i<points.length;i++)ctx.lineTo(points[i][0],points[i][1]);ctx.closePath();ctx.fill()}
function drawCharacter(x,y,w,h,color,enemy=false){
 ctx.save();ctx.translate(x,y);let unit=h/100;ctx.scale(unit,unit);
 // Boots, separate legs, torso, arms, square head and face.
 ctx.fillStyle='#1d2530';ctx.fillRect(-23,28,19,20);ctx.fillRect(4,28,19,20);
 ctx.fillStyle=enemy?'#6b252a':'#263b58';ctx.fillRect(-23,4,19,28);ctx.fillRect(4,4,19,28);
 ctx.fillStyle=enemy?'#8e3333':color;ctx.fillRect(-27,-28,54,39);
 ctx.fillStyle='#27323a';ctx.fillRect(-37,-24,12,38);ctx.fillRect(25,-24,12,38);
 ctx.fillStyle='#c69b75';ctx.fillRect(-23,-59,46,34);
 ctx.fillStyle='#342a23';ctx.fillRect(-24,-60,48,10);
 ctx.fillStyle='#17252e';ctx.fillRect(-13,-45,8,6);ctx.fillRect(7,-45,8,6);
 ctx.fillStyle='#523b31';ctx.fillRect(-4,-33,9,3);
 ctx.fillStyle='#162a33';ctx.fillRect(12,-5,40,9);ctx.fillRect(37,-12,7,12);
 ctx.fillStyle='#82969c';ctx.fillRect(18,-8,24,3);
 ctx.restore();}
function drawTank(x,y,w,h){ctx.save();ctx.translate(x,y);ctx.scale(w/150,h/100);
 // Two tracks with wheels, hull, turret, and long cannon.
 ctx.fillStyle='#1d2622';ctx.fillRect(-78,10,156,35);
 for(let i=-55;i<=55;i+=27){ctx.fillStyle='#39423a';ctx.beginPath();ctx.arc(i,28,13,0,Math.PI*2);ctx.fill();ctx.fillStyle='#7a8376';ctx.beginPath();ctx.arc(i,28,5,0,Math.PI*2);ctx.fill()}
 ctx.fillStyle='#53683c';ctx.fillRect(-67,-7,134,34);polygon([[-67,-7],[-44,-22],[49,-22],[67,-7]],'#71834a');
 ctx.fillStyle='#34472e';ctx.fillRect(-34,-42,68,27);ctx.fillStyle='#81935a';ctx.fillRect(-28,-45,56,8);
 ctx.fillStyle='#273b2b';ctx.fillRect(20,-34,91,12);ctx.fillStyle='#91a37b';ctx.fillRect(25,-34,79,4);
 ctx.fillStyle='#1c2a20';ctx.fillRect(100,-36,14,16);ctx.fillStyle='#a1ad83';ctx.fillRect(-12,-37,18,9);
 ctx.restore()}
function drawGrenade(x,y,w,h){ctx.save();ctx.translate(x,y);ctx.scale(w/60,h/80);
 ctx.fillStyle='#1b2a21';ctx.beginPath();ctx.ellipse(0,8,22,28,0,0,Math.PI*2);ctx.fill();
 ctx.fillStyle='#48653e';ctx.beginPath();ctx.ellipse(-4,4,14,20,0,0,Math.PI*2);ctx.fill();
 ctx.fillStyle='#222e2b';ctx.fillRect(-10,-29,20,13);ctx.fillStyle='#b6bdb3';ctx.fillRect(-13,-35,25,6);
 ctx.strokeStyle='#c8d1c7';ctx.lineWidth=5;ctx.beginPath();ctx.arc(13,-33,10,0,Math.PI*1.7);ctx.stroke();ctx.restore()}
'''
s=s.replace('function render(t){',helpers+'\nfunction render(t){',1)
# Distinct earth/grass floor against stone walls.
s=s.replace("ctx.fillStyle='#537947';ctx.fillRect(0,H/2,W,H/2);", "ctx.fillStyle='#9b7b4f';ctx.fillRect(0,H/2,W,H/2);for(let i=0;i<34;i++){let yy=H/2+(i/34)**1.8*H/2;ctx.fillStyle=i%2?'#8b6d46':'#b0905e';ctx.fillRect(0,yy,W,Math.max(1,D*(i/10+1)))}")
s=s.replace('shade*.46},${shade*.63},${shade*.43}', 'shade*.68},${shade*.70},${shade*.74}')
start=s.index("ctx.fillStyle='#14221d88';ctx.fillRect(x-w/2+4")
end=s.index('}}for(let e of fx)',start)
replacement="""ctx.fillStyle='#14221d88';ctx.fillRect(x-w/2+4,H/2-h*.42+5,w,h);
 if(s.type==='tank')drawTank(x,H/2+h*.06,w,h);
 else if(s.type==='grenade')drawGrenade(x,H/2,w*.6,h*.5);
 else if(s.type==='enemy'||s.type==='player')drawCharacter(x,H/2+h*.04,w,h,s.color||'#39c8ed',s.type==='enemy');
 else {ctx.fillStyle='#ffc66a';ctx.beginPath();ctx.arc(x,H/2,Math.max(3,w*.4),0,Math.PI*2);ctx.fill()}
"""
s=s[:start]+replacement+s[end+1:]
backup=p.with_name('index_before_visual_upgrade.html')
backup.write_text(p.read_text(encoding='utf-8'),encoding='utf-8')
p.write_text(s,encoding='utf-8')
print('Upgraded index.html. Backup saved as index_before_visual_upgrade.html')
