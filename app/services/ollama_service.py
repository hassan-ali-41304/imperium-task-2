import ollama
import time


class OllamaService:

    MODEL = "gemma:2b"

    @staticmethod
    def generate_response(prompt: str):

        start_time = time.time()

        response = ollama.chat(
            model=OllamaService.MODEL,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        latency = time.time() - start_time

        return {
            "response": response["message"]["content"],
            "latency": latency
        }