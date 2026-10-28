from pydantic import BaseModel
from typing import Optional

class Transaction(BaseModel):
    transactionID: Optional[float] = None
    holdingID: float
    sharePrice: float
    amount: float
    totalPrice: float
    transactionType: float
    transactionDate: float