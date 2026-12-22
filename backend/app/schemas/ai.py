from pydantic import BaseModel, Field


class StoryGenerateRequest(BaseModel):
    idea: str = Field(min_length=10, max_length=2000)
    genre: str = Field(min_length=2, max_length=50)
    setting: str = Field(min_length=2, max_length=150)


class StoryGenerateResponse(BaseModel):
    content: str

class Character(BaseModel):
    name: str
    role: str
    age: int


class StoryResponse(BaseModel):
    title: str
    genre: str
    synopsis: str
    characters: list[Character]
    themes: list[str]

class StoryAIResponse(BaseModel):
    title: str
    genre: str
    synopsis: str
    themes: list[str] = Field(min_length=1)
class CharacterAIResponse(BaseModel):
    name: str
    role: str
    gender: str
    age: int = Field(gt=0, le=120)
    appearance: str
    personality: str
    background: str
    abilities: list[str]
    strengths: list[str]
    weaknesses: list[str]
    motivation: str

class CharacterGenerateRequest(BaseModel):
    role: str = Field(min_length=2, max_length=50)
    gender: str = Field(min_length=2, max_length=30)
    age: int = Field(gt=0, le=120)
    genre: str = Field(min_length=2, max_length=50)
    concept: str = Field(min_length=10, max_length=1000)