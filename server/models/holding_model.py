from pydantic import BaseModel
from typing import Optional

class Holding(BaseModel):
    holdingID: Optional[float] = None
    portfolioID: float
    stockID: float