# Blockfront Arena V2

## Start locally
Install Node.js 20+, open a terminal in this folder, run `npm install`, then `npm start`. Open http://localhost:3000.

## Deploy for friends
Push these three files to a GitHub repository and deploy a Node web service on Render. Build command: `npm install`; start command: `npm start`. Open your deployed HTTPS site on computers or phones. Click **Create room** and share the six-character code; others click **Join room**. Rooms last while players are connected (up to 12).

## Controls
WASD move, mouse look, left-click fire, R reload, G grenade, E enter/exit tank near the middle. Tank cannon uses left-click and fires explosive shells with a 1.3-second cooldown. On mobile, drag the right side to look, left joystick to move, and use the on-screen buttons.

## Notes
The world uses procedural block shading and animated first-person weapon geometry, not external Minecraft textures. Multiplayer is a prototype: client-reported hits and explosion damage are not fully server-authoritative. Online grenade effects and AI bots are not synchronised. Do not use this server for competitive or untrusted public matches without hardening.
