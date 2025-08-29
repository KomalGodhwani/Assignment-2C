# models.py
from pydantic import BaseModel
from typing import List, Optional

class ScoreCreate(BaseModel):
    subject: str
    score: float

class StudentCreate(BaseModel):
    name: str
    department: str

class StudentResponse(BaseModel):
    id: int
    name: str
    department: str
    class Config:
        orm_mode = True

class StudentDetail(StudentResponse):
    scores: List[ScoreCreate] = []
