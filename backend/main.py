import os
import secrets
from fastapi import FastAPI, HTTPException, Header
from pydantic import BaseModel
from openai import OpenAI

app = FastAPI(title="Zaman Makinesi API")

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

class ChatRequest(BaseModel):
    message: str
    mode: str = "past"

def check_access(authorization):
    expected = os.environ.get("APP_ACCESS_TOKEN")
    if not expected or authorization != f"Bearer {expected}":
        raise HTTPException(status_code=401, detail="Yetkisiz erişim")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/chat")
def chat(request: ChatRequest, authorization: str = Header(default="")):
    check_access(authorization)

    if not os.environ.get("OPENAI_API_KEY"):
        raise HTTPException(status_code=500, detail="API anahtarı ayarlı değil")

    if not request.message.strip():
        raise HTTPException(status_code=400, detail="Mesaj boş olamaz")

    if request.mode == "future":
        role = "Kullanıcının gelecekteki hâlisin. Türkçe, samimi ve gerçekçi konuş."
    else:
        role = "Kullanıcının geçmişteki hâlisin. Türkçe, samimi ve gerçekçi konuş."

    try:
        response = client.responses.create(
            model=os.environ.get("OPENAI_MODEL", "gpt-4.1-mini"),
            instructions=role + " Rolünü koru ve Türkçe cevap ver.",
            input=request.message,
        )
        return {"reply": response.output_text}
    except Exception:
        raise HTTPException(status_code=502, detail="Yapay zekâ yanıt veremedi")
