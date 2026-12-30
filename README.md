# Blockfront Arena: online rooms

## Run locally
1. Install Node.js 20 or newer.
2. Open a terminal in this folder.
3. Run `npm install` then `npm start`.
4. Open `http://localhost:3000`.

## Play with friends over the internet
Deploy this entire folder as a **Node web service** (for example, on Render). Build command: `npm install`. Start command: `npm start`. Use the HTTPS address of the deployed service. One player selects **Create room** and shares the six-character code; others choose **Join room**.

Rooms are temporary, limited to 12 connections and disappear when empty. This is a prototype: movement and shots are relayed, and damage has only basic validation. It is not cheat-resistant or production-grade. Local file opening (`file://`) cannot host multiplayer.
