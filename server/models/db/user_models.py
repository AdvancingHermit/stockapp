from pydantic import BaseModel

class DBUserIn(BaseModel):
    username: str
    hashed_password: str

class DBUserToCheckOut(BaseModel):
    user_id: float
    username: str
    hashed_password: str

class DBUserOut(BaseModel):
    user_id: float
    username: str
