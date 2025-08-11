from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import models, schema, utils
from ..database import get_db
from typing import List

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.get("/", response_model=List[schema.userbase])
def get_users(db: Session = Depends(get_db)):                                                   
    return db.query(models.User).all()

@router.post("/", response_model=schema.userbase)
def create_user(adduser: schema.createuser, db: Session = Depends(get_db)):
    hashed_pw = utils.hash_password(adduser.password)
    new_user = models.User(email=adduser.email, password=hashed_pw)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.get("/{id}", response_model=schema.userbase)
def get_user(id: int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.put("/{id}", response_model=schema.userbase)
def update_user(id: int, up_user: schema.userbase, db: Session = Depends(get_db)):
    user_query = db.query(models.User).filter(models.User.id == id)
    if not user_query.first():
        raise HTTPException(status_code=404, detail="User not found")
    user_query.update(up_user.dict())
    db.commit()
    return user_query.first()
