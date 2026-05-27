from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.config.db import get_db
from app.models.user import UserRequest, UserResponse
from app.schema.user_schema import UserSchema

router = APIRouter(prefix='/user')

@router.get('/fetch')
def get_user():
    return {'message': 'User fetched successfully'}

@router.post('/', response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user: UserRequest, db: Session = Depends(get_db)):
    db_user = UserSchema(**user.model_dump())
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

