import pytest
from controllers.transaction_controller import create_transaction, get_portfolio_transactions, TransactionIn
from tests.controllers.helpers import create_user, UserIn, create_portfolio, PortfolioIn, create_holding, HoldingIn
from exceptions import AuthFailed
import datetime
from datetime import timezone

class TestTransactionControllerClass:
    def test_controller_create_and_get_transaction(self, transaction_service, auth_service, user_service, portfolio_service, holding_service):
        portfolio_user = create_user(user_service, auth_service, UserIn(username="test_user", password="test_pass"))
        holding_portfolio = create_portfolio(portfolio_service, auth_service, PortfolioIn(portfolio_name="test_port", user_id=portfolio_user.user_id), portfolio_user.session_token)
        transaction_holding = create_holding(holding_service, auth_service, HoldingIn(portfolio_id=holding_portfolio.portfolio_id, ticker="AAPL"), portfolio_user.session_token)

        test_transaction = TransactionIn(holding_id=transaction_holding.holding_id, share_price=300, amount=10, total_price=3010, transaction_type=1, transaction_date=datetime.datetime.now(tz=timezone.utc).timestamp() * 1000)
        created_transaction = create_transaction(transaction_service, auth_service, test_transaction, portfolio_user.session_token)
        assert transaction_holding.holding_id == test_transaction.holding_id == created_transaction.holding_id
        assert created_transaction.transaction_id != None
        assert created_transaction.transaction_id > 0

        portfolio_transactions = get_portfolio_transactions(transaction_service, auth_service, holding_portfolio.portfolio_id, portfolio_user.session_token)
        assert len(portfolio_transactions.transactions) == 1
        assert portfolio_transactions.transactions[0].transaction_id == created_transaction.transaction_id
        assert portfolio_transactions.transactions[0].holding_id == created_transaction.holding_id

    def test_controller_create_holding_auth(self, transaction_service, auth_service, user_service, portfolio_service, holding_service):
        portfolio_user = create_user(user_service, auth_service, UserIn(username="test_user", password="test_pass"))
        wrong_portfolio_user = create_user(user_service, auth_service, UserIn(username="test_user_2", password="test_pass"))

        holding_portfolio = create_portfolio(portfolio_service, auth_service, PortfolioIn(portfolio_name="test_port", user_id=portfolio_user.user_id), portfolio_user.session_token)
        wrong_holding_portfolio = create_portfolio(portfolio_service, auth_service, PortfolioIn(portfolio_name="test_port", user_id=wrong_portfolio_user.user_id), wrong_portfolio_user.session_token)

        transaction_holding = create_holding(holding_service, auth_service, HoldingIn(portfolio_id=holding_portfolio.portfolio_id, ticker="AAPL"), portfolio_user.session_token)
        wrong_transaction_holding = create_holding(holding_service, auth_service, HoldingIn(portfolio_id=wrong_holding_portfolio.portfolio_id, ticker="AAPL"), wrong_portfolio_user.session_token)

        test_transaction = TransactionIn(holding_id=transaction_holding.holding_id, share_price=300, amount=10, total_price=3010, transaction_type=1, transaction_date=datetime.datetime.now(tz=timezone.utc).timestamp() * 1000)
        
        with pytest.raises(AuthFailed):
            create_transaction(holding_service, auth_service, test_transaction, wrong_portfolio_user.session_token)

        portfolio_transactions = get_portfolio_transactions(transaction_service, auth_service, holding_portfolio.portfolio_id, portfolio_user.session_token)
        assert len(portfolio_transactions.transactions) == 0
        portfolio_transactions = get_portfolio_transactions(transaction_service, auth_service, wrong_holding_portfolio.portfolio_id, wrong_portfolio_user.session_token)
        assert len(portfolio_transactions.transactions) == 0
        
    def test_controller_get_holding_auth(self, transaction_service, auth_service, user_service, portfolio_service, holding_service):
        portfolio_user = create_user(user_service, auth_service, UserIn(username="test_user", password="test_pass"))
        wrong_portfolio_user = create_user(user_service, auth_service, UserIn(username="test_user_2", password="test_pass"))

        holding_portfolio = create_portfolio(portfolio_service, auth_service, PortfolioIn(portfolio_name="test_port", user_id=portfolio_user.user_id), portfolio_user.session_token)
        wrong_holding_portfolio = create_portfolio(portfolio_service, auth_service, PortfolioIn(portfolio_name="test_port", user_id=wrong_portfolio_user.user_id), wrong_portfolio_user.session_token)

        transaction_holding = create_holding(holding_service, auth_service, HoldingIn(portfolio_id=holding_portfolio.portfolio_id, ticker="AAPL"), portfolio_user.session_token)
        wrong_transaction_holding = create_holding(holding_service, auth_service, HoldingIn(portfolio_id=wrong_holding_portfolio.portfolio_id, ticker="AAPL"), wrong_portfolio_user.session_token)
        
        test_transaction = TransactionIn(holding_id=transaction_holding.holding_id, share_price=300, amount=10, total_price=3010, transaction_type=1, transaction_date=datetime.datetime.now(tz=timezone.utc).timestamp() * 1000)
        create_transaction(transaction_service, auth_service, test_transaction, portfolio_user.session_token)

        with pytest.raises(AuthFailed):
            get_portfolio_transactions(holding_service, auth_service, holding_portfolio.portfolio_id, wrong_portfolio_user.session_token)

        portfolio_transactions = get_portfolio_transactions(transaction_service, auth_service, holding_portfolio.portfolio_id, portfolio_user.session_token)
        assert len(portfolio_transactions.transactions) == 1
        portfolio_transactions = get_portfolio_transactions(transaction_service, auth_service, wrong_holding_portfolio.portfolio_id, wrong_portfolio_user.session_token)
        assert len(portfolio_transactions.transactions) == 0