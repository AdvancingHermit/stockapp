from pydantic import BaseModel

class UserIn(BaseModel):
    username: str
    hashed_password: str

class UserToCheck(BaseModel):
    user_id: float
    username: str
    hashed_password: str

class UserOut(BaseModel):
    user_id: float
    username: str
