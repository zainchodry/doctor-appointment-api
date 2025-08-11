from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class TokenData(BaseModel):
    user_id: Optional[int]

class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=6)
    full_name: Optional[str]
    is_doctor: Optional[bool] = False

class UserOut(BaseModel):
    id: int
    email: EmailStr
    full_name: Optional[str]
    is_doctor: bool
    is_active: bool

    class Config:
        orm_mode = True

class DoctorCreate(BaseModel):
    specialty: Optional[str]
    bio: Optional[str]
    location: Optional[str]

class DoctorOut(BaseModel):
    id: int
    user_id: int
    specialty: Optional[str]
    bio: Optional[str]
    location: Optional[str]

    class Config:
        orm_mode = True

class AppointmentCreate(BaseModel):
    doctor_id: int
    start_time: datetime
    end_time: datetime

class AppointmentOut(BaseModel):
    id: int
    patient_id: int
    doctor_id: int
    start_time: datetime
    end_time: datetime
    status: str

    class Config:
        orm_mode = True

class PrescriptionCreate(BaseModel):
    patient_id: int
    content: str

class PrescriptionOut(BaseModel):
    id: int
    patient_id: int
    doctor_id: Optional[int]
    content: str
    created_at: datetime

    class Config:
        orm_mode = True