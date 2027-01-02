from models.api.holding_models import HoldingIn, HoldingOut, HoldingsOut
from services.db.interfaces.holding_interface import HoldingDB
from services.db.interfaces.auth_interface import DBAuth
from exceptions import AuthFailed

def create_holding(holding_db_service: HoldingDB, auth_db_service: DBAuth, new_holding: HoldingIn, session_token: str) -> HoldingOut:
    if not auth_db_service.auth_portfolio_session_token(new_holding.portfolio_id, session_token):
        raise AuthFailed()

    return holding_db_service.create_holding(new_holding)

def get_portfolio_holdings(holding_db_service: HoldingDB, auth_db_service: DBAuth, portfolio_id: float, session_token: str) -> HoldingsOut:
    if not auth_db_service.auth_portfolio_session_token(portfolio_id, session_token):
        raise AuthFailed()

    return holding_db_service.get_holdings_from_portfolio(portfolio_id)