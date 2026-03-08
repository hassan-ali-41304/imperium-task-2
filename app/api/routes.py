from fastapi import APIRouter
from app.models.chat_models import ChatRequest
from app.services.ollama_service import OllamaService
from app.services.openai_service import OpenAIService
from app.services.neo4j_service import GraphService


router = APIRouter()


@router.post("/chat/local")
def chat_local(request: ChatRequest):

    result = OllamaService.generate_response(request.message)

    GraphService.save_chat(
        user=request.user,
        prompt=request.message,
        response=result["response"],
        latency=result["latency"]
    )

    return {
        "user": request.user,
        "response": result["response"],
        "latency": result["latency"]
    }



@router.post("/chat/compare")
def compare_models(request: ChatRequest):

    local_result = OllamaService.generate_response(request.message)

    openai_result = OpenAIService.generate_response(request.message)

    return {
        "prompt": request.message,

        "local_model": {
            "model": "gemma:2b",
            "response": local_result["response"],
            "latency_seconds": local_result["latency"]
        },

        "openai_model": {
            "model": "gpt-4o-mini",
            "response": openai_result["response"],
            "latency_seconds": openai_result["latency"]
        }
    }