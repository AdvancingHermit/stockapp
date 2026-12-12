from pydantic import BaseModel
from typing import Optional

class Portfolio(BaseModel):
    portfolio_id: Optional[float] = None
    portfolio_name: str
    user_id: float