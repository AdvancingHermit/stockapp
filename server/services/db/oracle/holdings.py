from services.db.interfaces.holding_interface import HoldingDB, HoldingIn, HoldingOut, HoldingsOut
from services.db.oracle.oracle_db import OracleDBPool
from sql.stock.stock_queries import load_stock_sql
import oracledb

class OracleHoldingDB(HoldingDB):
    def __init__(self, oracle_pool: OracleDBPool):
        super().__init__()
        self.pool = oracle_pool

    def create_holding(self, new_holding: HoldingIn) -> HoldingOut:
        with self.pool.get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(load_stock_sql("get_stock_from_ticker"), {"ticker": new_holding.ticker})
                row = cursor.fetchone()
                stock_id = 0
                name = None

                if row is None:
                    stock_id_var = cursor.var(oracledb.NUMBER)
                    cursor.execute(load_stock_sql("create_stock"), {"ticker": new_holding.ticker, "stockID": stock_id_var})
                    stock_id = int(stock_id_var.getvalue()[0])
                else:
                    stock_id, name = row[0], row[1]

                holding_id_var = cursor.var(oracledb.NUMBER)
                cursor.execute(load_stock_sql("create_holding"), {"portfolioID": new_holding.portfolio_id, "stockID": stock_id, "holdingIDOut": holding_id_var})
                holding_id = int(holding_id_var.getvalue()[0])
                connection.commit()
                return HoldingOut(holding_id=holding_id, stock_id=stock_id, ticker=new_holding.ticker, name=name)

    def get_holdings_from_portfolio(self, portfolio_id: float) -> HoldingsOut:
        with self.pool.get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(load_stock_sql("get_portfolio_holdings"), {"portfolioID": portfolio_id})
                rows = cursor.fetchall() 
                holdings = [
                    HoldingOut(holding_id=holding_id, stock_id=stock_id, ticker=ticker, name=name) for holding_id, stock_id, ticker, name in rows
                ]
                return HoldingsOut(holdings=holdings)
            