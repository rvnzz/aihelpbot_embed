from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from llama_cpp import Llama
import uvicorn
import os

app = FastAPI(title="Embedding Microservice")

# Получаем путь к модели из переменной окружения
MODEL_PATH = os.getenv("MODEL_PATH", "./models/llama-2-7b.Q4_K_M.gguf")

# Инициализация модели
model = Llama(
    model_path=MODEL_PATH,
    embedding=True,
    n_ctx=512
)

class TextRequest(BaseModel):
    texts: List[str]

@app.post("/embeddings")
async def create_embeddings(request: TextRequest):
    try:
        embeddings = []
        for text in request.texts:
            embedding = model.embed(text)
            embeddings.append(embedding)
        
        return {
            "status": "success",
            "embeddings": embeddings
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, workers=1)
