from src.src.user.models import UserModel
from src.src.user.dtos import UserSchema
from sqlalchemy.orm import Session

def register_user(body:UserSchema,db:Session):
    return body