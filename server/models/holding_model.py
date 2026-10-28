from pydantic import BaseModel
from typing import Optional

class Holding(BaseModel):
    holdingID: Optional[float] = None
    ticker: str
    portfolioID: float
    stockID: float