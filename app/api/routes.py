from fastapi import APIRouter
from app.models.chat_models import ChatRequest
from app.services.ollama_service import OllamaService

router = APIRouter()


@router.post("/chat/local")
def chat_local(request: ChatRequest):

    result = OllamaService.generate_response(request.message)

    return {
        "user": request.user,
        "response": result["response"],
        "latency": result["latency"]
    }