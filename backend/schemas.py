from pydantic import BaseModel, EmailStr, Field
from typing import List, Optional

class UserCreate(BaseModel):
    name: str = Field(..., min_length=2)
    email: EmailStr
    password: str = Field(..., min_length=6)

class UserOut(BaseModel):
    id: int
    name: str
    email: str
    class Config:
        from_attributes = True

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class QuizCreate(BaseModel):
    title: str
    description: Optional[str] = None
    created_by: int

class QuizOut(BaseModel):
    id: int
    title: str
    description: Optional[str]
    created_by: int
    class Config:
        from_attributes = True

class OptionCreate(BaseModel):
    option_text: str
    is_correct: bool = False

class QuestionCreate(BaseModel):
    question_text: str
    options: List[OptionCreate]