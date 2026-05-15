from google import genai
from app.core.config import settings
from app.core.logger import logger

import json


class GeminiService:

    def __init__(self):

        self.client = genai.Client(
            api_key=settings.GEMINI_API_KEY
        )

    def generate_response(
        self,
        prompt: str,
    ):

        try:

            response = self.client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt,
            )

            return response.text

        except Exception as error:

            logger.error(
                f"Gemini response failed: {error}"
            )

            return ""

    def extract_questions(
        self,
        text: str,
    ):

        prompt = f"""
        Extract all exam questions from the text.

        Return ONLY valid JSON array.

        Format:

        [
            {{
                "question_number": "1",
                "question_text": "...",
                "option_a": "...",
                "option_b": "...",
                "option_c": "...",
                "option_d": "...",
                "correct_answer": null,
                "question_type": "MCQ",
                "has_image": false
            }}
        ]

        Text:
        {text}
        """

        try:

            response = self.client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt,
            )

            cleaned = (
                response.text
                .replace("```json", "")
                .replace("```", "")
                .strip()
            )

            data = json.loads(cleaned)

            logger.info(
                f"AI extracted {len(data)} questions"
            )
            logger.info(data[:2])  # Log first 2 questions for verification
            return data

        except Exception as error:

            logger.error(
                f"Gemini extraction failed: {error}"
            )

            return []