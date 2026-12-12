from pydantic import BaseModel
from typing import Optional

class Portfolio(BaseModel):
    portfolioID: Optional[float] = None
    portfolioName: str
    userID: float