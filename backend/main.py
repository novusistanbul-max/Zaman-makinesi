import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from openai import OpenAI

app = FastAPI(title="Zaman Makinesi API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["POST", "GET"],
    allow_headers=["*"],
)

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

class ChatRequest(BaseModel):
    message: str
    mode: str = "past"

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/chat")
def chat(request: ChatRequest):
    if not os.environ.get("OPENAI_API_KEY"):
        raise HTTPException(status_code=500, detail="API anahtarı sunucuda ayarlı değil")

    if not request.message.strip():
        raise HTTPException(status_code=400, detail="Mesaj boş olamaz")

    if request.mode == "future":
        role = "Kullanıcının gelecekteki hâlisin. Türkçe, samimi ve gerçekçi konuş."
    else:
        role = "Kullanıcının geçmişteki hâlisin. Türkçe, samimi ve gerçekçi konuş."

    try:
        response = client.responses.create(
            model=os.environ.get("OPENAI_MODEL", "gpt-4.1-mini"),
            instructions=role + " Kendini yapay zekâ olarak tanıtma; rolünü koru.",
            input=request.message,
        )
        return {"reply": response.output_text}
    except Exception:
        raise HTTPException(status_code=502, detail="Yapay zekâ yanıt veremedi")
