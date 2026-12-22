from app.services.ai_service import AIService
from app.services.prompt_service import PromptService


prompts = PromptService.build_story_prompt(
    idea="A boy discovers four elemental powers.",
    genre="Fantasy Adventure",
    setting="Ancient Japan"
)

try:
    result = AIService.generate_response(
        system_prompt=prompts["system_prompt"],
        user_prompt=prompts["user_prompt"]
    )

    print("\n--- GENERATED ANIME STORY ---")
    print(result.model_dump_json(indent=4))

except Exception as error:
    print("AI generation failed:", error)