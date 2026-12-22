from fastapi import APIRouter, Depends

from app.core.security import get_current_user
from app.schemas.auth import UserResponse

router = APIRouter(
    prefix="/auth",
    tags=['Authentication']
)

@router.get("/me", response_model=UserResponse)
async def get_me(current_user=Depends(get_current_user)):
    return UserResponse(
        id=str(current_user.id),
        email=current_user.email
    )