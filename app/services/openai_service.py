from openai import OpenAI
import time
from app.config.settings import settings


class OpenAIService:

    client = OpenAI(api_key=settings.OPENAI_API_KEY)

    MODEL = "gpt-4o-mini"

    @staticmethod
    def generate_response(prompt: str):

        start_time = time.time()

        response = OpenAIService.client.chat.completions.create(
            model=OpenAIService.MODEL,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        latency = time.time() - start_time

        return {
            "response": response.choices[0].message.content,
            "latency": latency
        }