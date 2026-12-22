from datetime import datetime
from pydantic import BaseModel, Field,ConfigDict
from uuid import UUID

class ProjectCreate(BaseModel):
    title:str= Field(min_length=1,max_length=150)
    description:str|None = None
    project_type:str='anime'
    thumbnail_url: str | None = None
    genre: str | None = None
    logline: str | None = None
    synopsis: str | None = None
    format: str | None = None
    status: str = "Concept Draft"
    aspect_ratio: str | None = None

class ProjectUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=150)
    description: str | None = None
    project_type: str | None = None
    thumbnail_url: str | None = None
    logline: str | None = None
    synopsis: str | None = None
    genre: str | None = None
    format: str | None = None
    status: str | None = None
    aspect_ratio: str | None = None
    model_config = ConfigDict(extra="forbid")

class ProjectResponse(BaseModel):
    id: UUID
    user_id: UUID
    title: str
    description: str | None
    project_type: str
    status: str
    thumbnail_url: str | None
    created_at: datetime
    updated_at: datetime
    genre: str | None = None
    logline: str | None = None
    synopsis: str | None = None
    format: str | None = None
    aspect_ratio: str | None = None