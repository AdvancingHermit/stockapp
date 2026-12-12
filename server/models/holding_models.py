from pydantic import BaseModel
from typing import Optional

class HoldingIn(BaseModel):
    portfolio_id: float
    ticker: str

class HoldingOut(BaseModel):
    holding_id: float
    stock_id: float
    ticker: str
    name: Optional[str] = None

class HoldingsOut(BaseModel):
    holdings: list[HoldingOut]
