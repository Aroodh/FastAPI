from fastapi import HTTPException,Depends,status,APIRouter
from .. import models,schemas,utils
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db


router=APIRouter(
    prefix='/users',
    tags=['Users']
)


@router.post('/',response_model=schemas.User)
def create_user(user:schemas.CreateUser,db: Session=Depends(get_db)):
    hashed_pwd=utils.hash(user.password)
    user.password=hashed_pwd
    new_user=models.User(**user.dict())
    email=db.query(models.User).filter(models.User.email==user.email).first()
    if email:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail='The email is already exist'
        )
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.get('/',response_model=List[schemas.User])
def get_users(db: Session=Depends(get_db)):
    users=db.query(models.User).all()
    if not users:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="No users found"
        )
    return users

@router.get('/{id}',response_model=schemas.User)
def get_user(id:int,db: Session=Depends(get_db)):
    user=db.query(models.User).filter(models.User.id==id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="The user not found"
        )
    return user
    





