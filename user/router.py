from fastapi import APIRouter,status,Depends
from src.src.user.dtos import UserSchema
from sqlalchemy.orm import Session
from src.src.utils.db import get_db
from src.src.user.controller import register_user

user_route=APIRouter(prefix="/user")

@user_route.post("/register",status_code=status.HTTP_201_CREATED)
def user_register(body:UserSchema,db:Session=Depends(get_db)):
    return register_user(body,db)