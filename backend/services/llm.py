from google import genai
from google.genai import types

from config import settings



class LLMService:
    def __init__(self):
        self.client = genai.Client(
            api_key=settings.GEMINI_API_KEY
        )

        self.model = "gemini-3.5-flash"

    def generate_response(self,prompt: str) -> str:
        """
        Generate response from Gemini LLM.
        """

        try:
            response = self.client.models.generate_content(
                model=self.model,
                contents=prompt,
                config=types.GenerateContentConfig(
                    temperature=0.7,
                    max_output_tokens=1024,
                ),
            )

            return response.text

        except Exception as e:
            return f"LLM Error: {str(e)}"


llm_service = LLMService()