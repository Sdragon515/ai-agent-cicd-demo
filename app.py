from collections import Counter

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="AI Text Utility Service")


class TextInput(BaseModel):
    text: str


@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "ai-text-utility"}


@app.post("/analyze")
def analyze_text(payload: TextInput):
    cleaned = payload.text.strip()
    if not cleaned:
        raise HTTPException(status_code=400, detail="Text input cannot be empty")
    words = cleaned.split()
    return {
        "word_count": len(words),
        "char_count": len(cleaned),
        "preview": cleaned[:50],
    }


@app.post("/keywords")
def extract_keywords(payload: TextInput):
    cleaned = payload.text.strip().lower()
    if not cleaned:
        raise HTTPException(status_code=400, detail="Text input cannot be empty")
    words = [w.strip(".,!?") for w in cleaned.split() if len(w.strip(".,!?")) > 3]
    top_words = [word for word, _ in Counter(words).most_common(3)]
    return {"top_keywords": top_words}
