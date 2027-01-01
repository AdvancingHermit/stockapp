from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class TransactionIn(BaseModel):
    holding_id: float
    share_price: float
    amount: float
    total_price: float
    transaction_type: float
    transaction_date: float

class TransactionOut(BaseModel):
    transaction_id: float
    holding_id: float
    ticker: str
    name: Optional[str] = None
    share_price: float
    amount: float
    total_price: float
    transaction_type: float
    transaction_date: datetime

class TransactionsOut(BaseModel):
    transactions: list[TransactionOut]