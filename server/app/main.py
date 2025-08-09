from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os

app = FastAPI(title="EchoPost API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], allow_methods=["*"], allow_headers=["*"], allow_credentials=True
)

@app.get("/health")
def health():
    return {"ok": True, "env": os.getenv("APP_ENV","dev")}

class DraftIn(BaseModel):
    idea: str
    tone: str = "neutral"
    network: str = "linkedin"  # linkedin|x|threads

@app.post("/posts/draft")
def draft_post(p: DraftIn):
    opener = "🔥 " if p.network=="linkedin" else ""
    cta = "— Written with EchoPost (referral comes here)"
    text = f"{opener}{p.idea}\n\n({p.tone} tone)\n\n{cta}"
    return {"draft": text}
