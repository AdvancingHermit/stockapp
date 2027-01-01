from typing import Protocol
from models.api.portfolio_models import PortfolioIn, PortfolioOut, PortfoliosOut

class PortfolioDB(Protocol):
    def create_porfolio(self, new_portfolio: PortfolioIn) -> PortfolioOut:
        raise NotImplementedError

    def get_portfolios_from_user(self, user_id: float) -> PortfoliosOut:
        raise NotImplementedError