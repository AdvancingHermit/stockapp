import pytest
from services.db.interfaces.transaction_interface import TransactionIn
from services.db.oracle.transactions import OracleTransactionDB
from tests.oracle.helpers import create_test_user, create_test_portfolio, create_test_holding
import datetime
from datetime import timezone

class TestOracleTransactionClass:
    def test_oracle_create_transaction(self, oracle_db_pool):
        transaction_service_db = OracleTransactionDB(oracle_db_pool)
        portfolio_user = create_test_user(oracle_db_pool, "portfolio_user")
        holding_portfolio = create_test_portfolio(oracle_db_pool, portfolio_user.user_id, "holding_portfolio")
        transaction_holding = create_test_holding(oracle_db_pool, holding_portfolio.portfolio_id, "AAPL")

        test_transaction = TransactionIn(holding_id=transaction_holding.holding_id, share_price=300, amount=10, total_price=3010, transaction_type=1, transaction_date=datetime.datetime.now(tz=timezone.utc).timestamp() * 1000)
        new_db_transaction = transaction_service_db.create_transaction(test_transaction)
        assert transaction_holding.holding_id == test_transaction.holding_id == new_db_transaction.holding_id
        assert "AAPL" == new_db_transaction.ticker
        assert new_db_transaction.transaction_id != None
        assert new_db_transaction.transaction_id > 0

        transactions_in_holding = transaction_service_db.get_transactions_from_portfolio(holding_portfolio.portfolio_id)
        assert len(transactions_in_holding.transactions) == 1
        assert transactions_in_holding.transactions[0].transaction_id == new_db_transaction.transaction_id
        assert transactions_in_holding.transactions[0].holding_id == new_db_transaction.holding_id
        assert transactions_in_holding.transactions[0].ticker == new_db_transaction.ticker

    def test_oracle_get_portfolio_transactions_sees_all_transactions(self, oracle_db_pool):
        transaction_service_db = OracleTransactionDB(oracle_db_pool)
        portfolio_user = create_test_user(oracle_db_pool, "portfolio_user")
        holding_portfolio = create_test_portfolio(oracle_db_pool, portfolio_user.user_id, "holding_portfolio_1")
        transaction_holding_1 = create_test_holding(oracle_db_pool, holding_portfolio.portfolio_id, "AAPL")
        transaction_holding_2 = create_test_holding(oracle_db_pool, holding_portfolio.portfolio_id, "AMZN")

        test_transaction_1 = TransactionIn(holding_id=transaction_holding_1.holding_id, share_price=300, amount=10, total_price=3010, transaction_type=1, transaction_date=datetime.datetime.now(tz=timezone.utc).timestamp() * 1000)
        test_transaction_2 = TransactionIn(holding_id=transaction_holding_2.holding_id, share_price=200, amount=10, total_price=2010, transaction_type=1, transaction_date=datetime.datetime.now(tz=timezone.utc).timestamp() * 1000)

        new_db_transaction_1 = transaction_service_db.create_transaction(test_transaction_1)
        new_db_transaction_2 = transaction_service_db.create_transaction(test_transaction_2)

        transactions_in_holding = transaction_service_db.get_transactions_from_portfolio(holding_portfolio.portfolio_id)
        assert len(transactions_in_holding.transactions) == 2
        found_first = False
        found_second = False
        for transaction in transactions_in_holding.transactions:
            if new_db_transaction_1.transaction_id == transaction.transaction_id:
                found_first = True
            if new_db_transaction_2.transaction_id == transaction.transaction_id:
                found_second = True

        assert found_first
        assert found_second