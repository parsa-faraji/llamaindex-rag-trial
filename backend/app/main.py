import os
from fastapi import FastAPI
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title='RAG Backend', version="0.1.0")

@app.get("/health") 
def health():
    return {
        "status": "ok",
        "env": os.getenv("APP_ENV", "unknown")
        }