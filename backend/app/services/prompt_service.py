from app.prompts.story_prompts import (
    STORY_SYSTEM_PROMPT,
    STORY_USER_PROMPT,
    CHARACTER_SYSTEM_PROMPT,
    CHARACTER_USER_PROMPT,
)

class PromptService:

    @staticmethod
    def build_story_prompt(idea: str, genre: str, setting: str):
        return {
            "system_prompt": STORY_SYSTEM_PROMPT,
            "user_prompt": STORY_USER_PROMPT.format(
                idea=idea,
                genre=genre,
                setting=setting
            )
        }

    @staticmethod
    def build_character_prompt(
        role: str,
        gender: str,
        age: int,
        genre: str,
        concept: str
    ):
        return {
            "system_prompt": CHARACTER_SYSTEM_PROMPT,
            "user_prompt": CHARACTER_USER_PROMPT.format(
                role=role,
                gender=gender,
                age=age,
                genre=genre,
                concept=concept
            )
        }