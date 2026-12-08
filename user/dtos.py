from pydantic import BaseModel

class UserSchema(BaseModel):
    id:int =None
    name:str
    username:str
    hash_password:str
    email:str
    mobile_number:int