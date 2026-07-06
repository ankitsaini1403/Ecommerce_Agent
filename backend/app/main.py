from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine
from app.routers import auth, chat, products

Base.metadata.create_all(bind=engine)

app = FastAPI(title="E-Commerce Multi-Agent API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173", "http://127.0.0.1:5173",
        "http://localhost:5174", "http://127.0.0.1:5174",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(chat.router)
app.include_router(products.router)


@app.get("/")
def root():
    return {"status": "ok", "service": "ecommerce-multiagent-api"}


@app.get("/health")
def health():
    return {"status": "healthy"}
