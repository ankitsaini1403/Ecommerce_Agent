# 🛍️ ShopMind — Multi-Agent AI E-Commerce Shopping Assistant

> An intelligent **AI-powered shopping assistant** built using **LangGraph**, **FastAPI**, **React**, and **SQLite**. ShopMind uses a **multi-agent architecture** where specialized AI agents collaborate to understand user queries, search products, recommend items, perform shopping actions, and generate natural responses.

---

## 📌 Overview

ShopMind is a full-stack AI application that combines modern web development with agentic AI. Instead of relying on a single LLM, multiple specialized agents work together to complete shopping-related tasks such as:

- 🔍 Product Search
- 💡 Personalized Recommendations
- ⚖️ Product Comparison
- 🛒 Cart Management
- 📦 Checkout
- 📜 Order Tracking
- 💬 Natural Language Conversation

Every agent execution is recorded and displayed to the user through an **Agent Trace Viewer**, making the reasoning process transparent.

---

# ✨ Features

### 🤖 Multi-Agent Architecture

- Planner Agent
- Research Agent
- Recommendation Agent
- Action Agent
- Response Agent

---

### 🛍️ Smart Shopping

- Search products
- Recommend products
- Compare products
- Add products to cart
- Checkout
- Track orders

---

### 👤 Authentication

- User Registration
- Secure Login
- JWT Authentication
- Protected APIs

---

### 💬 AI Chat

Natural language shopping assistant powered by:

- LangGraph
- Optional Groq LLM
- Rule-based fallback (offline mode)

---

### 📊 Dashboard

- Featured Products
- User Statistics
- Shopping Overview

---

### 🗂 Conversation History

- Stores every conversation
- Persistent chat history
- View previous interactions

---

### 🔎 Agent Trace

View every AI decision step:

```
Planner
    ↓
Researcher
    ↓
Recommender
    ↓
Action
    ↓
Responder
```

---

### 💾 Database

Persistent storage using SQLite:

- Users
- Products
- Conversations
- Messages
- Cart
- Orders
- Order Items

---

# 🏗️ Architecture

```
                        React + Vite Frontend
 ┌──────────────────────────────────────────────────────────────┐
 │ Login │ Dashboard │ Chat │ History │ Cart │ Orders           │
 └──────────────────────────────┬───────────────────────────────┘
                                │
                           REST API + JWT
                                │
 ┌──────────────────────────────▼───────────────────────────────┐
 │                      FastAPI Backend                         │
 │                                                              │
 │ /auth  /chat  /products  /cart  /orders                      │
 │                                                              │
 │                LangGraph Multi-Agent Workflow                │
 │                                                              │
 │ Planner → Researcher → Recommender → Action → Responder      │
 │                                                              │
 └──────────────────────────────┬───────────────────────────────┘
                                │
                           SQLite Database
```

---

# 🤖 Agent Workflow

## 🧠 Planner Agent

Responsible for:

- Intent Detection
- Keyword Extraction
- Budget Detection
- Category Identification

Example:

```
User:
Recommend a laptop under $1000
```

↓

```
Intent:
recommend

Category:
Laptop

Budget:
1000
```

---

## 🔍 Research Agent

Responsible for:

- Product Search
- Database Queries
- Filter Products

---

## ⭐ Recommendation Agent

Ranks products based on:

- Rating
- Stock
- Purchase History
- User Preferences

---

## ⚡ Action Agent

Performs real operations:

- Add to Cart
- Checkout
- Order Status
- Save to Database

---

## 💬 Response Agent

Generates the final response shown to the user.

---

# 🛠 Tech Stack

## Frontend

- React
- Vite
- React Router
- Context API
- CSS

## Backend

- FastAPI
- LangGraph
- SQLAlchemy
- Pydantic
- JWT Authentication

## AI

- LangGraph
- LangChain
- Groq (Optional)
- Rule-Based Fallback

## Database

- SQLite

---

# 📂 Project Structure

```
ShopMind/
│
├── backend/
│   ├── app/
│   │   ├── agents/
│   │   ├── routers/
│   │   ├── models.py
│   │   ├── schemas.py
│   │   ├── auth.py
│   │   ├── config.py
│   │   ├── database.py
│   │   └── main.py
│   │
│   ├── seed_data.py
│   ├── requirements.txt
│   └── .env.example
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── context/
│   │   ├── pages/
│   │   └── api.js
│   │
│   └── package.json
│
└── README.md
```

---

# 🚀 Getting Started

## 1️⃣ Clone Repository

```bash
git clone https://github.com/yourusername/shopmind.git

cd shopmind
```

---

## 2️⃣ Backend Setup

```bash
cd backend

python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Copy environment variables

```bash
cp .env.example .env
```

Seed sample products

```bash
python seed_data.py
```

Run server

```bash
uvicorn app.main:app --reload
```

Backend

```
http://localhost:8000
```

Swagger

```
http://localhost:8000/docs
```

---

## 3️⃣ Frontend Setup

```bash
cd frontend

npm install

npm run dev
```

Frontend

```
http://localhost:5173
```

---

# 🔐 Environment Variables

```
JWT_SECRET_KEY=your_secret_key

ACCESS_TOKEN_EXPIRE_MINUTES=60

GROQ_API_KEY=your_groq_api_key
```

> **Note:** If `GROQ_API_KEY` is not provided, ShopMind automatically switches to a fast rule-based offline mode.

---

# 💬 Example Queries

```
Recommend me a laptop under $1000

Show me gaming headphones

Compare smartwatches

Add Nova Phone X12 to my cart

Checkout

What's my order status?

Show my cart

Recommend wireless earbuds
```

---

# 📸 Screenshots

Add screenshots here after uploading your project.

```
📷 Login

📷 Dashboard

📷 Chat

📷 Agent Trace

📷 Cart

📷 Orders
```

---

# 🔮 Future Improvements

- ✅ RAG Integration
- ✅ Vector Database
- ✅ Product Embeddings
- ✅ Semantic Search
- ✅ PostgreSQL
- ✅ Docker
- ✅ Redis Cache
- ✅ Payment Gateway
- ✅ Admin Dashboard
- ✅ Recommendation Engine
- ✅ Wishlist
- ✅ Product Reviews
- ✅ Email Notifications
- ✅ CI/CD Pipeline

---

# 📚 Learning Outcomes

This project demonstrates:

- Multi-Agent AI Systems
- LangGraph Workflows
- FastAPI Backend Development
- React Frontend Development
- JWT Authentication
- SQLAlchemy ORM
- REST API Design
- Database Modeling
- State Management
- AI-powered Shopping Assistants

---

# 👨‍💻 Author

**Ankit Saini**


If you found this project helpful, please consider giving it a ⭐ on GitHub.

It helps others discover the project and motivates future improvements.
