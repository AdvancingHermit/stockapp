from models.api.portfolio_models import PortfolioIn, PortfoliosOut
from services.db.interfaces.portfolio_interface import PortfolioDB
from services.db.interfaces.auth_interface import DBAuth

def create_portfolio(portfolio_db_service: PortfolioDB, auth_db_service: DBAuth, new_portfolio: PortfolioIn, session_token: str) -> None:
    if not auth_db_service.auth_user_session_token(new_portfolio.user_id, session_token):
        return None

    portfolio_db_service.create_porfolio(new_portfolio)

def get_user_portfolios(portfolio_db_service: PortfolioDB, auth_db_service: DBAuth, user_id: float, session_token: str) -> PortfoliosOut | None:
    if not auth_db_service.auth_user_session_token(user_id, session_token):
        return None

    return portfolio_db_service.get_portfolios_from_user(user_id)