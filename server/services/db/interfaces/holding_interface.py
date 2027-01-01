from typing import Protocol
from models.api.holding_models import HoldingIn, HoldingOut, HoldingsOut

class HoldingDB(Protocol):
    def create_holding(self, new_holding: HoldingIn) -> HoldingOut:
        raise NotImplementedError

    def get_holdings_from_portfolio(self, portfolio_id: float) -> HoldingsOut:
        raise NotImplementedError