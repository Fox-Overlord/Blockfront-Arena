const http=require('http'),fs=require('fs'),path=require('path');
const {WebSocketServer,WebSocket}=require('ws');
const PORT=process.env.PORT||3000,rooms=new Map();
const server=http.createServer((req,res)=>{if(req.url==='/'||req.url==='/index.html'){res.writeHead(200,{'Content-Type':'text/html; charset=utf-8'});fs.createReadStream(path.join(__dirname,'index.html')).pipe(res)}else{res.writeHead(404);res.end('Not found')}});
const wss=new WebSocketServer({server});let nextId=1;
const code=()=>Math.random().toString(36).slice(2,8).toUpperCase();
function send(ws,obj){if(ws.readyState===WebSocket.OPEN)ws.send(JSON.stringify(obj))}
function broadcast(room,obj,except){for(const ws of room.clients)if(ws!==except)send(ws,obj)}
function leave(ws){const room=rooms.get(ws.room);if(!room)return;room.clients.delete(ws);broadcast(room,{type:'left',id:ws.id});if(!room.clients.size)rooms.delete(ws.room);ws.room=null}
wss.on('connection',ws=>{ws.id=nextId++;ws.room=null;ws.lastState=0;ws.lastShot=0;ws.isAlive=true;ws.on('pong',()=>ws.isAlive=true);ws.on('message',raw=>{if(raw.length>4096)return;let m;try{m=JSON.parse(raw)}catch{return}if(!m||typeof m.type!=='string')return;
if(m.type==='create'||m.type==='join'){leave(ws);let c;if(m.type==='create'){do{c=code()}while(rooms.has(c));rooms.set(c,{clients:new Set()})}else{c=String(m.code||'').toUpperCase().replace(/[^A-Z0-9]/g,'').slice(0,6);if(!rooms.has(c))return send(ws,{type:'error',message:'Room not found'});}const room=rooms.get(c);if(room.clients.size>=12)return send(ws,{type:'error',message:'Room full (12 players)'});ws.room=c;room.clients.add(ws);send(ws,{type:'joined',code:c,id:ws.id,players:[...room.clients].filter(p=>p!==ws).map(p=>({id:p.id,...(p.state||{x:3.5,y:3.5,a:0,hp:100,tank:false})}))});broadcast(room,{type:'new',id:ws.id},ws);return}
const room=rooms.get(ws.room);if(!room)return;
if(m.type==='state'){if(Date.now()-ws.lastState<35)return;ws.lastState=Date.now();const n=v=>typeof v==='number'&&Number.isFinite(v);if(!n(m.x)||!n(m.y)||!n(m.a)||m.x<1||m.x>19||m.y<1||m.y>19)return;ws.state={x:m.x,y:m.y,a:m.a,tank:!!m.tank,hp:Math.max(0,Math.min(100,Number(m.hp)||0)),gun:['rifle','smg','sniper'].includes(m.gun)?m.gun:'rifle',color:/^#[0-9a-f]{6}$/i.test(m.color)?m.color:'#33c9ed'};broadcast(room,{type:'state',id:ws.id,...ws.state},ws)}
if(m.type==='shot'||m.type==='grenade'){if(Date.now()-ws.lastShot<70)return;ws.lastShot=Date.now();broadcast(room,{type:m.type,id:ws.id,x:ws.state?.x,y:ws.state?.y,a:ws.state?.a},ws)}
if(m.type==='hit'){const target=[...room.clients].find(p=>p.id===m.id);if(!target||target===ws||!ws.state||!target.state)return;const d=Math.hypot(ws.state.x-target.state.x,ws.state.y-target.state.y);if(d>18)return;const damage=Math.max(0,Math.min(40,Number(m.damage)||0));target.state.hp=Math.max(0,target.state.hp-damage);send(target,{type:'damage',damage,from:ws.id});if(target.state.hp===0){send(target,{type:'respawn'});target.state.hp=100;broadcast(room,{type:'kill',id:ws.id});}}
});ws.on('close',()=>leave(ws));ws.on('error',()=>leave(ws))});
setInterval(()=>{for(const ws of wss.clients){if(!ws.isAlive){ws.terminate();continue}ws.isAlive=false;ws.ping()}},30000);
server.listen(PORT,'0.0.0.0',()=>console.log('Blockfront online listening on '+PORT));
