# ShopMind Frontend (React + Vite)

React 19 + Vite SPA for the ShopMind multi-agent shopping assistant.

## Setup

```bash
npm install
npm run dev
```

Runs at http://localhost:5173 and talks to the backend at http://localhost:8000
(hardcoded in `src/api.js` — change `BASE_URL` there if needed).

## Pages
- `/login`, `/register` — JWT auth
- `/dashboard` — stats + featured products
- `/chat`, `/chat/:conversationId` — multi-agent chat with trace viewer
- `/history` — all saved conversations (SQLite-backed)
- `/cart`, `/orders` — cart & order management
