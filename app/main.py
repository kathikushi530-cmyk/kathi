from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.db import create_db_and_tables
from app.routers import auth, ingest, questions, search, papers

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def startup():
    create_db_and_tables()

app.include_router(auth.router)
app.include_router(ingest.router)
app.include_router(questions.router)
app.include_router(search.router)
app.include_router(papers.router)

@app.get("/health")
def health():
    return {"ok": True}
