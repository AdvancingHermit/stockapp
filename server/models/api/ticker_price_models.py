from pydantic import BaseModel
from datetime import datetime

class TickersPriceIn(BaseModel):
    tickers: list[str]
    period: str

class TickerPriceOut(BaseModel):
    current_price: float
    one_day_change: float
    historic_prices: dict[datetime, float]

class TickerPricesOut(BaseModel):
    prices: dict[str, TickerPriceOut]