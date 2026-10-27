from pydantic import BaseModel
from typing import Optional

class Portfolio(BaseModel):
    portfolioID: Optional[float] = None
    userID: float
    portfolioName: str