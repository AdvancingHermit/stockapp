from pydantic import BaseModel

class UserIn(BaseModel):
    username: str
    password: str

class UserToCheck(BaseModel):
    username: str
    password: str

class UserOut(BaseModel):
    user_id: float
    username: str
    session_token: str
