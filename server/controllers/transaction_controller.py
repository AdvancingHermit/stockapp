from models.api.transaction_models import TransactionIn, TransactionOut, TransactionsOut
from services.db.interfaces.transaction_interface import TransactionDB
from services.db.interfaces.auth_interface import DBAuth
from exceptions import AuthFailed

def create_transaction(transaction_db_service: TransactionDB, auth_db_service: DBAuth, new_transaction: TransactionIn, session_token: str) -> TransactionOut:
    if not auth_db_service.auth_holding_session_token(new_transaction.holding_id, session_token):
        raise AuthFailed()

    return transaction_db_service.create_transaction(new_transaction)

def get_portfolio_transactions(transaction_db_service: TransactionDB, auth_db_service: DBAuth, portfolio_id: float, session_token: str) -> TransactionsOut:
    if not auth_db_service.auth_portfolio_session_token(portfolio_id, session_token):
        raise AuthFailed()

    return transaction_db_service.get_transactions_from_portfolio(portfolio_id)