from pydantic import BaseModel
from typing import List, Optional

class ScoreBase(BaseModel):
    subject: str
    score: float

class ScoreCreate(ScoreBase):
    pass

class ScoreResponse(ScoreBase):
    id: int
    class Config:
        orm_mode = True

class StudentBase(BaseModel):
    name: str
    department: str

class StudentCreate(StudentBase):
    pass

class StudentResponse(StudentBase):
    id: int
    scores: List[ScoreResponse] = []
    class Config:
        orm_mode = True
