from pydantic import BaseModel
from typing import Optional

class Stock(BaseModel):
    stockID: Optional[float] = None
    ticker: str
    name: Optional[str] = None