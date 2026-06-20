import openai
import json
from tenacity import retry, stop_after_attempt, wait_fixed, RetryError
from app.core.config import settings
from app.core.logging import logger

openai.api_key = settings.OPENAI_API_KEY

class AIService:
    @retry(stop=stop_after_attempt(2), wait=wait_fixed(1))
    def _call_openai(self, prompt: str, system: str = "") -> str:
        response = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=300
        )
        return response.choices[0].message.content

    def analyze_sentiment(self, comment: str) -> dict:
        try:
            system = (
                "Ты – анализатор тональности. Ответь строго в формате JSON: "
                '{"sentiment": "positive" или "negative" или "neutral", "score": число от -1 до 1}'
            )
            prompt = f"Проанализируй тональность комментария: {comment}"
            raw = self._call_openai(prompt, system)
            # Пытаемся распарсить JSON
            return json.loads(raw)
        except (RetryError, Exception) as e:
            logger.error(f"AI sentiment analysis failed: {e}")
            return {"sentiment": "unknown", "score": 0}

    def generate_reply(self, comment: str) -> str:
        try:
            system = "Ты – вежливый ассистент. Ответь кратко и по делу, поблагодари за обращение."
            prompt = f"Напиши ответ на обращение: {comment}"
            return self._call_openai(prompt, system)
        except Exception as e:
            logger.error(f"AI reply generation failed: {e}")
            return "Благодарим за обращение! Мы свяжемся с вами в ближайшее время."