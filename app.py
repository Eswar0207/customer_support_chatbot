from __future__ import annotations

from fastapi import FastAPI
from pydantic import BaseModel

from chatbot import CustomerSupportChatbot


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    query: str
    intent: str
    intent_confidence: float
    intent_source: str
    matched_faq_id: str
    matched_question: str
    faq_score: float
    response: str


chatbot = CustomerSupportChatbot()
app = FastAPI(title="Customer Support Chatbot", version="1.0.0")


@app.get("/")
def read_root() -> dict[str, str]:
    return {"message": "Customer Support Chatbot API is running."}


@app.post("/chat", response_model=ChatResponse)
def chat(payload: ChatRequest) -> ChatResponse:
    return ChatResponse(**chatbot.respond(payload.message))


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
