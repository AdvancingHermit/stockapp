import pytest
from services.db.interfaces.portfolio_interface import PortfolioIn
from services.db.oracle.portfolios import OraclePortfolioDB
from tests.oracle.helpers import create_test_user

class TestOraclePortfolioClass:
    def test_oracle_create_portfolio(self, oracle_db_pool):
        portfolio_service_db = OraclePortfolioDB(oracle_db_pool)
        portfolio_user = create_test_user(oracle_db_pool, "portfolio_user")

        test_portfolio = PortfolioIn(portfolio_name="test_port_1", user_id=portfolio_user.user_id)
        new_db_portfolio = portfolio_service_db.create_porfolio(test_portfolio)
        assert "test_port_1" == test_portfolio.portfolio_name == new_db_portfolio.portfolio_name
        assert new_db_portfolio.portfolio_id != None
        assert new_db_portfolio.portfolio_id > 0

        portfolios_in_db = portfolio_service_db.get_portfolios_from_user(portfolio_user.user_id)
        assert len(portfolios_in_db.portfolios) == 1
        assert portfolios_in_db.portfolios[0].portfolio_id == new_db_portfolio.portfolio_id
        assert portfolios_in_db.portfolios[0].portfolio_name == new_db_portfolio.portfolio_name