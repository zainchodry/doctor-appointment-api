from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from typing import List
from app.database import get_db
from app.models import Doctor, User
from app.schemas import DoctorCreate, DoctorOut
from app.utils.jwt_handler import get_current_user

router = APIRouter(prefix="/doctors", tags=["Doctors"])



@router.post("/", response_model=DoctorOut)
async def create_doctor_profile(
    doctor: DoctorCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if not current_user.is_doctor:
        raise HTTPException(status_code=403, detail="Only doctors can create a profile")




    existing = await db.execute(select(Doctor).where(Doctor.user_id == current_user.id))
    if existing.scalars().first():
        raise HTTPException(status_code=400, detail="Doctor profile already exists")

    new_doc = Doctor(user_id=current_user.id, **doctor.dict())
    db.add(new_doc)
    await db.commit()
    await db.refresh(new_doc)
    return new_doc



@router.get("/", response_model=List[DoctorOut])
async def list_doctors(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Doctor))
    return result.scalars().all()


@router.get("/{doctor_id}", response_model=DoctorOut)
async def get_doctor(doctor_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Doctor).where(Doctor.id == doctor_id))
    doctor = result.scalars().first()
    if not doctor:
        raise HTTPException(status_code=404, detail="Doctor not found")
    return doctor
