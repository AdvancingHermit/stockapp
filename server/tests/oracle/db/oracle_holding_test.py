import pytest
from services.db.interfaces.holding_interface import HoldingIn
from services.db.oracle.holdings import OracleHoldingDB
from tests.oracle.helpers import create_test_user, create_test_portfolio

class TestOracleHoldingClass:
    def test_oracle_create_holding(self, oracle_db_pool):
        holding_service_db = OracleHoldingDB(oracle_db_pool)
        portfolio_user = create_test_user(oracle_db_pool, "portfolio_user")
        holding_portfolio = create_test_portfolio(oracle_db_pool, portfolio_user.user_id, "holding_portfolio")

        test_holding = HoldingIn(portfolio_id=holding_portfolio.portfolio_id, ticker="AAPL")
        new_db_holding = holding_service_db.create_holding(test_holding)
        assert "AAPL" == test_holding.ticker == new_db_holding.ticker
        assert new_db_holding.holding_id != None
        assert new_db_holding.holding_id > 0
        assert new_db_holding.stock_id != None
        assert new_db_holding.stock_id > 0

        holdings_in_db = holding_service_db.get_holdings_from_portfolio(holding_portfolio.portfolio_id)
        assert len(holdings_in_db.holdings) == 1
        assert holdings_in_db.holdings[0].holding_id == new_db_holding.holding_id
        assert holdings_in_db.holdings[0].stock_id == new_db_holding.stock_id
        assert holdings_in_db.holdings[0].ticker == new_db_holding.ticker

    def test_oracle_create_holding_does_note_create_duplicate_stock_row(self, oracle_db_pool):
        holding_service_db = OracleHoldingDB(oracle_db_pool)
        portfolio_user_1 = create_test_user(oracle_db_pool, "portfolio_user_1")
        holding_portfolio_1 = create_test_portfolio(oracle_db_pool, portfolio_user_1.user_id, "holding_portfolio_1")
        portfolio_user_2 = create_test_user(oracle_db_pool, "portfolio_user_2")
        holding_portfolio_2 = create_test_portfolio(oracle_db_pool, portfolio_user_2.user_id, "holding_portfolio_2")

        test_holding_1 = HoldingIn(portfolio_id=holding_portfolio_1.portfolio_id, ticker="AAPL")
        new_db_holding_1 = holding_service_db.create_holding(test_holding_1)
        test_holding_2 = HoldingIn(portfolio_id=holding_portfolio_2.portfolio_id, ticker="AAPL")
        new_db_holding_2 = holding_service_db.create_holding(test_holding_2)
        assert "AAPL" == new_db_holding_1.ticker == new_db_holding_2.ticker
        assert new_db_holding_1.stock_id == new_db_holding_2.stock_id

        holdings_in_db_1 = holding_service_db.get_holdings_from_portfolio(holding_portfolio_1.portfolio_id)
        holdings_in_db_2 = holding_service_db.get_holdings_from_portfolio(holding_portfolio_2.portfolio_id)
        assert holdings_in_db_1.holdings[0].stock_id == holdings_in_db_2.holdings[0].stock_id
