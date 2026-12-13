from pydantic import BaseModel

class PortfolioIn(BaseModel):
    portfolio_name: str
    user_id: float

class PortfolioOut(BaseModel):
    portfolio_id: float
    portfolio_name: str

class PortfoliosOut(BaseModel):
    portfolios: list[PortfolioOut]