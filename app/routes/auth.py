from sqlalchemy.ext.asyncio import AsyncSession
from app.database import *
from app.schemas import *
from app.models import *
from app import models 
from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.future import select
from app.utils.jwt_handler import *
from app.utils.password_handler import *



router = APIRouter()


@router.post("/login", response_model=Token)
async def login(user: UserCreate, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User).where(User.email == user.email))
    db_user = result.scalars().first()

    if not db_user or not verify_password(user.password, db_user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid Credentials")

    token = access_token({"sub": db_user.email})
    return {"access_token": token, "token_type": "bearer"}




@router.post("/register", response_model=UserOut)
async def register(user: UserCreate, db: AsyncSession = Depends(get_db)):
    existing_user = await db.execute(select(User).where(User.email == user.email))
    new_user = existing_user.scalars().first()
    if new_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email Already Exists")

    hashed_pw = hash_password(user.password)

    final_user = models.User(
        email=user.email,
        full_name=user.full_name,
        hashed_password=hashed_pw
    )

    db.add(final_user)
    await db.commit()
    await db.refresh(final_user)
    return final_user

