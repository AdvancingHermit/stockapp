from services.db.interfaces.transaction_interface import TransactionDB, TransactionIn, TransactionOut, TransactionsOut
from services.db.oracle.oracle_db import OracleDBPool
from sql.stock.stock_queries import load_stock_sql
from datetime import datetime, timezone

class OracleTransactionDB(TransactionDB):
    def __init__(self, oracle_pool: OracleDBPool):
        super().__init__()
        self.pool = oracle_pool
        
    def create_transaction(self, new_transaction: TransactionIn):
        with self.pool.get_connection() as connection:
            with connection.cursor() as cursor:
                transaction_date = datetime.fromtimestamp(new_transaction.transaction_date / 1000, tz=timezone.utc)
                cursor.execute(load_stock_sql("create_transaction"), 
                            {"holdingID": new_transaction.holding_id, "sharePrice": new_transaction.share_price, "amount": new_transaction.amount, "totalPrice": new_transaction.total_price, "transactionType": new_transaction.transaction_type, "transactionDate": transaction_date})
                connection.commit()

    def get_transactions_from_portfolio(self, portfolio_id: float) -> TransactionsOut:
        with self.pool.get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(load_stock_sql("get_portfolio_transactions"), 
                            {"portfolioID": portfolio_id})

                rows = cursor.fetchall()
                holdings = [
                    TransactionOut(transaction_id=transaction_id, holding_id=holding_id, ticker=ticker, 
                                                    name=name, share_price=share_price, amount=amount, total_price=total_price, 
                                                    transaction_type=transaction_type, transaction_date=transaction_date) 
                    for transaction_id, holding_id, ticker, name, share_price, amount, total_price, transaction_type, transaction_date in rows
                ]
                return TransactionsOut(holdings=holdings)