<<<<<<< HEAD
# 🛍 ShopMind — Multi-Agent E-Commerce Assistant

An agentic e-commerce shopping assistant built with **LangGraph** (multi-agent
orchestration), **FastAPI** (JWT-secured backend), **SQLite** (persistence),
and a **React + Vite** dashboard/chat frontend. Runs entirely on your local
machine — no Docker, no external services required.


## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      React + Vite Frontend                   │
│   Login/Register · Dashboard · Chat (agent trace) · History  │
│   Cart · Orders                                               │
└───────────────────────────┬───────────────────────────────────┘
                             │ REST + JWT Bearer token
┌───────────────────────────▼───────────────────────────────────┐
│                       FastAPI Backend                         │
│  /api/auth   /api/chat   /api/products   /api/cart /api/orders│
│                                                                 │
│           ┌─────────────────────────────────────┐             │
│           │        LangGraph Agent Graph         │             │
│           │                                       │             │
│           │   Planner ──► Researcher ──► Recommender           │
│           │      │             │                │  │           │
│           │      └──► Action ──┴────────────► Responder        │
│           └─────────────────────────────────────┘             │
│                                                                 │
│                    SQLite (ecommerce_agent.db)                 │
│     users · products · conversations · messages                │
│     cart_items · orders · order_items                          │
└─────────────────────────────────────────────────────────────────┘
```

## Agents

| Agent | Responsibility |
|---|---|
| **Planner** | Parses the user's message into an intent (`search`, `recommend`, `compare`, `add_to_cart`, `checkout`, `order_status`, `chit_chat`), extracts keywords/category/price filters. |
| **Researcher** | Queries the SQLite product catalog using the planner's filters. |
| **Recommender** | Ranks candidate products by rating, stock, and the user's past purchase history (personalization). |
| **Action** | Executes real side effects: add to cart, checkout (creates an order), order status lookup — all persisted to SQLite. |
| **Responder** | Synthesizes the final natural-language reply from all upstream agent outputs. |

Each agent's output is logged into a `trace`, which the frontend displays
per-message ("show agent trace") for full transparency into the multi-agent
decision process. The **Action** node is the only agent authorized to mutate
state (cart/orders) — a clean separation between reasoning and effects.

**LLM usage is optional.** If you set `GROQ_API_KEY` in `backend/.env`
(free key at [console.groq.com/keys](https://console.groq.com/keys)), the
Planner and Responder use a Groq-hosted model (default
`llama-3.3-70b-versatile`) for smarter intent parsing and more natural
replies. Without a key, everything runs on fast, deterministic rule-based
logic — the whole system works fully offline out of the box.

## Tech Stack

- **Backend:** Python 3.11, FastAPI, LangGraph, SQLAlchemy, SQLite, python-jose (JWT), passlib (bcrypt)
- **LLM (optional):** Groq via `langchain-groq`
- **Frontend:** React 19, Vite, React Router, react-markdown

## Prerequisites

- Python **3.11** (recommended; 3.10+/3.12 also work)
- Node.js 18+ and npm
- No Docker, no external services required

## Backend Setup

```bash
cd backend
python3.11 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env            # edit JWT_SECRET_KEY; GROQ_API_KEY optional

python seed_data.py             # creates ecommerce_agent.db and seeds 20 products
uvicorn app.main:app --reload --port 8000
```

Backend runs at **http://localhost:8000**. Interactive API docs: `/docs`.

## Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

Frontend runs at **http://localhost:5173** and calls the backend at
`http://localhost:8000` (see `src/api.js`).

## Using It

1. Open http://localhost:5173, register a new account (JWT issued & stored).
2. Go to **Chat** and try:
   - "recommend me a laptop under 1000"
   - "show me headphones"
   - "compare smartwatches"
   - "add nova phone x12 to my cart"
   - "checkout"
   - "what's my order status?"
3. Check **Cart** / **Orders** to see the Action agent's real writes to SQLite.
4. Check **History** to see all saved conversations — everything persists
   across restarts since it's all in `backend/ecommerce_agent.db`.
5. Click "show agent trace" under any assistant reply to see exactly what
   the Planner → Researcher → Recommender/Action → Responder pipeline did.

## Project Structure

```
ecommerce-agent/
├── backend/
│   ├── app/
│   │   ├── main.py              FastAPI app, CORS, router registration
│   │   ├── config.py            Settings (JWT secret, DB url, LLM key)
│   │   ├── database.py          SQLAlchemy engine/session
│   │   ├── models.py            User, Product, Conversation, Message,
│   │   │                        CartItem, Order, OrderItem
│   │   ├── schemas.py           Pydantic request/response models
│   │   ├── auth.py              JWT create/verify, password hashing
│   │   ├── agents/
│   │   │   ├── state.py         Shared LangGraph AgentState TypedDict
│   │   │   ├── llm.py           Optional Groq wrapper w/ graceful fallback
│   │   │   ├── planner.py       Planner agent
│   │   │   ├── researcher.py    Researcher agent
│   │   │   ├── recommender.py   Recommendation agent
│   │   │   ├── action.py        Action agent (cart/checkout/orders)
│   │   │   ├── responder.py     Final response synthesis
│   │   │   └── graph.py         LangGraph StateGraph wiring
│   │   └── routers/
│   │       ├── auth.py          /api/auth/register, /login, /me
│   │       ├── chat.py          /api/chat, conversation history CRUD
│   │       └── products.py      /api/products, /api/cart, /api/orders
│   ├── seed_data.py             Seeds 20 sample products
│   ├── requirements.txt
│   └── .env.example
└── frontend/
    ├── src/
    │   ├── api.js                Fetch wrapper + JWT header injection
    │   ├── context/AuthContext.jsx
    │   ├── components/Layout.jsx Sidebar nav + conversation history
    │   └── pages/
    │       ├── Login.jsx / Register.jsx
    │       ├── Dashboard.jsx     Stats + featured products
    │       ├── Chat.jsx          Multi-agent chat UI w/ trace viewer
    │       ├── History.jsx       Full conversation history
    │       ├── Cart.jsx
    │       └── Orders.jsx
    └── package.json
```

## Notes & Extending

- **Security**: change `JWT_SECRET_KEY` in `.env` before any real use; tokens
  expire after 60 minutes by default (`ACCESS_TOKEN_EXPIRE_MINUTES`).
- **Database**: SQLite file lives at `backend/ecommerce_agent.db`. Delete it
  and re-run `seed_data.py` to reset everything.
- **Adding agents**: add a new node function in `app/agents/`, then wire it
  into `app/agents/graph.py`'s `StateGraph` with the appropriate conditional
  edges.
- **Swapping the LLM**: `app/agents/llm.py` is the only place that talks to
  Groq — swap in another provider there without touching agent logic.

### Before pushing to git

Make sure your `.gitignore` excludes local/secret artifacts:

```gitignore
# backend
backend/venv/
backend/__pycache__/
backend/**/__pycache__/
backend/*.db
backend/.env

# frontend
frontend/node_modules/
frontend/dist/

