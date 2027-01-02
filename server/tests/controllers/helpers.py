from controllers.user_controller import create_user, UserIn, UserOut, UserDB
from controllers.portfolio_controller import create_portfolio, PortfolioIn, PortfolioOut, PortfolioDB
from controllers.holdings_controller import create_holding, HoldingIn, HoldingOut, HoldingDB
from controllers.transaction_controller import create_transaction, TransactionIn, TransactionOut, TransactionDB
from services.db.interfaces.auth_interface import DBAuth

def create_test_user(user_service: UserDB, auth_service: DBAuth, username: str) -> UserOut:
    return create_user(user_service, auth_service, UserIn(username=username, password="test_password"))

def create_test_portfolio(portfolio_service: PortfolioDB, auth_service: DBAuth, new_portfolio: PortfolioIn, session_token: str) -> PortfolioOut:
    return create_portfolio(portfolio_service, auth_service, new_portfolio, session_token)

def create_test_holding(holding_service: HoldingDB, auth_service: DBAuth, new_holding: HoldingIn, session_token: str) -> HoldingOut:
    return create_holding(holding_service, auth_service, new_holding, session_token)

def create_test_transaction(transaction_service: TransactionDB, auth_service: DBAuth, new_transaction: TransactionIn, session_token: str) -> TransactionOut:
    return create_transaction(transaction_service, auth_service, new_transaction, session_token)