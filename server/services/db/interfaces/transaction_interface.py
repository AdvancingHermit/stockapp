from typing import Protocol
from models.api.transaction_models import TransactionIn, TransactionOut, TransactionsOut 

class TransactionDB(Protocol):
    def create_transaction(self, new_transaction: TransactionIn) -> TransactionOut:
        raise NotImplementedError

    def get_transactions_from_portfolio(self, portfolio_id: float) -> TransactionsOut:
        raise NotImplementedError