from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(
    title="Imperium AI Assignment",
    description="FastAPI backend integrating Ollama, OpenAI and Neo4j",
    version="1.0"
)

app.include_router(router)

@app.get("/")
def root():
    return {"message": "API running successfully"}
