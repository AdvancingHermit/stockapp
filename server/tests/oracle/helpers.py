from services.db.oracle.oracle_db import OracleDBPool
from services.db.oracle.users import OracleUserDB, DBUserIn, DBUserOut
from services.db.oracle.portfolios import OraclePortfolioDB, PortfolioIn, PortfolioOut

def create_test_user(oracle_db_pool: OracleDBPool, username: str) -> DBUserOut:
    user_service_db = OracleUserDB(oracle_db_pool)
    test_user = DBUserIn(username=username, hashed_password="test_pass_hashed_in")
    return user_service_db.create_user(test_user)

def create_test_portfolio(oracle_db_pool: OracleDBPool, user_id: float, portfolio_name: str) -> PortfolioOut:
    portfolio_service_db = OraclePortfolioDB(oracle_db_pool)
    test_portfolio = PortfolioIn(portfolio_name=portfolio_name, user_id=user_id)
    return portfolio_service_db.create_porfolio(test_portfolio)