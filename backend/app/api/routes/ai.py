from fastapi import APIRouter, HTTPException

from app.schemas.ai import (
    StoryGenerateRequest,
    StoryAIResponse,
    CharacterGenerateRequest,
    CharacterAIResponse
)
from app.services.ai_service import AIService
from app.services.prompt_service import PromptService

router = APIRouter(prefix="/ai", tags=["AI Generation"])




@router.post(
    "/generate-character",
    response_model=CharacterAIResponse
)
async def generate_character(request: CharacterGenerateRequest):

    try:
        prompts = PromptService.build_character_prompt(
            role=request.role,
            gender=request.gender,
            age=request.age,
            genre=request.genre,
            concept=request.concept
        )

        result = AIService.generate_response(
            system_prompt=prompts["system_prompt"],
            user_prompt=prompts["user_prompt"],
            response_schema=CharacterAIResponse
        )

        return result

    except Exception as error:
        raise HTTPException(
            status_code=502,
            detail=f"Character generation failed: {str(error)}"
        )