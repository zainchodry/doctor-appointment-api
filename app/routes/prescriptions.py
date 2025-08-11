from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from typing import List
from app.database import get_db
from app.models import Prescription, User
from app.schemas import PrescriptionCreate, PrescriptionOut
from app.utils.jwt_handler import get_current_user
from datetime import datetime

router = APIRouter(prefix="/prescriptions", tags=["Prescriptions"])

# Create prescription (only doctor)
@router.post("/", response_model=PrescriptionOut)
async def create_prescription(
    prescription: PrescriptionCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if not current_user.is_doctor:
        raise HTTPException(status_code=403, detail="Only doctors can create prescriptions")

    new_prescription = Prescription(
        patient_id=prescription.patient_id,
        doctor_id=current_user.id,
        content=prescription.content,
        created_at=datetime.utcnow()
    )
    db.add(new_prescription)
    await db.commit()
    await db.refresh(new_prescription)
    return new_prescription

# Get prescriptions for logged-in patient
@router.get("/me", response_model=List[PrescriptionOut])
async def get_my_prescriptions(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    result = await db.execute(
        select(Prescription).where(Prescription.patient_id == current_user.id)
    )
    return result.scalars().all()

# Get all prescriptions by doctor (for themselves)
@router.get("/doctor/me", response_model=List[PrescriptionOut])
async def get_doctor_prescriptions(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if not current_user.is_doctor:
        raise HTTPException(status_code=403, detail="Only doctors can view their prescriptions")

    result = await db.execute(
        select(Prescription).where(Prescription.doctor_id == current_user.id)
    )
    return result.scalars().all()
