import json

from openrouter import OpenRouter
from pydantic import ValidationError

from app.core.config import settings
from app.schemas.ai import StoryAIResponse,CharacterAIResponse


class AIService:

    @staticmethod
    def generate_response(
        system_prompt: str,
        user_prompt: str,
        response_schema
    ):

        with OpenRouter(
            api_key=settings.OPENROUTER_API_KEY
        ) as client:

            response = client.responses.send(
                model=settings.OPENROUTER_MODEL,
                input=[
                    {
                        "role": "system",
                        "content": system_prompt
                    },
                    {
                        "role": "user",
                        "content": user_prompt
                    }
                ],
                temperature=0.8,
                max_output_tokens=2000
            )

            if response.status != "completed":
                print("AI response status:", response.status)
                print("AI response error:", getattr(response, "error", None))
                print(
        "AI incomplete details:",
                getattr(response, "incomplete_details", None)
    )
                print("AI response output:", getattr(response, "output", None))

                raise RuntimeError(
        f"AI generation failed with status: {response.status}"
            )

            result = "".join(
                part.text
                for item in response.output
                if item.type == "message"
                for part in item.content
                if part.type == "output_text"
            )

            try:
                data = json.loads(result)

                validated_response = response_schema.model_validate(data)
                return validated_response

            except json.JSONDecodeError as error:
                raise ValueError("AI returned invalid JSON") from error

            except ValidationError as error:
                raise ValueError("AI returned an invalid story structure") from error