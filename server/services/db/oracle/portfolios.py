from services.db.interfaces.portfolio_interface import PortfolioIn, PortfolioOut, PortfoliosOut, PortfolioDB
from services.db.oracle.oracle_db import OracleDBPool
from sql.stock.stock_queries import load_stock_sql

class OraclePortfolioDB(PortfolioDB):
    def __init__(self, oracle_pool: OracleDBPool):
        super().__init__()
        self.pool = oracle_pool
        
    def create_porfolio(self, new_portfolio: PortfolioIn):
        with self.pool.get_connection() as connection:
            with connection.cursor() as cursor:                
                cursor.execute(load_stock_sql("create_portfolio"), {"userID": new_portfolio.user_id, "portfolioName": new_portfolio.portfolio_name})
                connection.commit()

    def get_portfolios_from_user(self, user_id: float) -> PortfoliosOut:
        with self.pool.get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(load_stock_sql("get_user_portfolios"), {"userID": user_id})
                rows = cursor.fetchall()
                portfolios = [
                    PortfolioOut(portfolio_id=portfolio_id, portfolio_name=portfolio_name) for portfolio_id, portfolio_name in rows
                ]
                return PortfoliosOut(portfolios=portfolios)