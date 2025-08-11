from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from typing import List
from app.database import get_db
from app.models import Appointment, User
from app.schemas import AppointmentCreate, AppointmentOut
from app.utils.jwt_handler import get_current_user

router = APIRouter(prefix="/appointments", tags=["Appointments"])




@router.post("/", response_model=AppointmentOut)
async def book_appointment(
    appointment: AppointmentCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.is_doctor:
        raise HTTPException(status_code=403, detail="Doctors cannot book appointments")

    
    conflict_query = await db.execute(
        select(Appointment).where(
            Appointment.doctor_id == appointment.doctor_id,
            Appointment.start_time < appointment.end_time,
            Appointment.end_time > appointment.start_time
        )
    )
    if conflict_query.scalars().first():
        raise HTTPException(status_code=400, detail="Time slot already booked")


    new_appointment = Appointment(
        patient_id=current_user.id,
        doctor_id=appointment.doctor_id,
        start_time=appointment.start_time,
        end_time=appointment.end_time,
        status="booked"
    )
    db.add(new_appointment)
    await db.commit()
    await db.refresh(new_appointment)
    return new_appointment




@router.get("/me", response_model=List[AppointmentOut])
async def get_my_appointments(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    result = await db.execute(
        select(Appointment).where(Appointment.patient_id == current_user.id)
    )
    return result.scalars().all()






@router.patch("/{appointment_id}/cancel")
async def cancel_appointment(
    appointment_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)


):
    
    result = await db.execute(select(Appointment).where(Appointment.id == appointment_id))
    appointment = result.scalars().first()
    if not appointment:
        raise HTTPException(status_code=404, detail="Appointment not found")
    if appointment.patient_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not allowed")
    
    appointment.status = "cancelled"
    db.add(appointment)
    await db.commit()
    return {"message": "Appointment cancelled"}


