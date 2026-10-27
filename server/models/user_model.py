from pydantic import BaseModel
from typing import Optional

class User(BaseModel):
    userID: Optional[float] = None
    username: str
    password: str
