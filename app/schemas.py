from pydantic import BaseModel, Field, EmailStr
from typing import Optional
from datetime import datetime

class CollegeCreate(BaseModel):
    name: str
    code: str = Field(min_length=2, max_length=20)

class CollegeOut(BaseModel):
    id: int
    name: str
    code: str
    created_at: datetime

    class Config:
        from_attributes = True

class StudentCreate(BaseModel):
    college_id: int
    roll_no: str
    name: str
    email: EmailStr

class StudentOut(BaseModel):
    id: int
    college_id: int
    roll_no: str
    name: str
    email: EmailStr
    created_at: datetime
    class Config:
        from_attributes = True

class EventCreate(BaseModel):
    college_id: int
    title: str
    type: str
    start_at: datetime
    end_at: datetime
    capacity: Optional[int] = None

class EventOut(BaseModel):
    id: int
    college_id: int
    title: str
    type: str
    start_at: datetime
    end_at: datetime
    capacity: Optional[int]
    created_at: datetime
    class Config:
        from_attributes = True

class RegisterIn(BaseModel):
    student_id: int

class AttendanceIn(BaseModel):
    student_id: int
    present: bool = True

class FeedbackIn(BaseModel):
    student_id: int
    rating: int = Field(ge=1, le=5)
    comment: Optional[str] = None
