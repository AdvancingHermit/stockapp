from models.api.portfolio_models import PortfolioIn, PortfolioOut, PortfoliosOut
from services.db.interfaces.portfolio_interface import PortfolioDB
from services.db.interfaces.auth_interface import DBAuth
from exceptions import AuthFailed

def create_portfolio(portfolio_db_service: PortfolioDB, auth_db_service: DBAuth, new_portfolio: PortfolioIn, session_token: str) -> PortfolioOut:
    if not auth_db_service.auth_user_session_token(new_portfolio.user_id, session_token):
        raise AuthFailed()

    return portfolio_db_service.create_porfolio(new_portfolio)

def get_user_portfolios(portfolio_db_service: PortfolioDB, auth_db_service: DBAuth, user_id: float, session_token: str) -> PortfoliosOut:
    if not auth_db_service.auth_user_session_token(user_id, session_token):
        raise AuthFailed()

    return portfolio_db_service.get_portfolios_from_user(user_id)