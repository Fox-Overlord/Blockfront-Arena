# Blockfront Arena V5: complete replacement

Includes the entire website and multiplayer server. No patch script is needed.

## Local play
Install Node.js 20+, open a terminal in this folder, run `npm install`, then `npm start`. Open http://localhost:3000.

## Internet multiplayer
Upload this folder to GitHub and deploy as a Node web service on Render. Build command: `npm install`; start command: `npm start`. Visit the deployed HTTPS address on PC or mobile. One player clicks Create room, then shares the six-character code; others enter it and click Join room. Rooms support up to 12 connections and disappear when empty.

## Controls
WASD move, mouse aim, left-click shoot, R reload, G grenade, E enter/exit tank near the centre. In a tank, left-click fires an explosive shell every 1.3 seconds. Mobile has a movement joystick, look dragging and buttons.

## Prototype limitations
Player position and direct damage are networked, but server-side anti-cheat is not implemented. Grenades, bots and all explosion effects are not fully synchronised between clients. Visuals use 2D raycasting with detailed sprites rather than a full 3D engine.

## New in V5
A bottom-screen health bar and ammo counter, tank-mode status banner, cannon reload countdown, and distinct tank appearance for other players driving tanks.

## V5 desktop HUD fix
HUD now uses a fixed, high-z-index layer and a gameplay class so it is visible on desktop as well as mobile.
