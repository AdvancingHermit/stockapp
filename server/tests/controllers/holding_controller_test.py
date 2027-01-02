import pytest
from controllers.holdings_controller import create_holding, get_portfolio_holdings, HoldingIn
from tests.controllers.helpers import create_user, UserIn, create_portfolio, PortfolioIn
from exceptions import AuthFailed

class TestHoldingControllerClass:
    def test_controller_create_and_get_holding(self, holding_service, auth_service, user_service, portfolio_service):
        portfolio_user = create_user(user_service, auth_service, UserIn(username="test_user", password="test_pass"))
        holding_portfolio = create_portfolio(portfolio_service, auth_service, PortfolioIn(portfolio_name="test_port", user_id=portfolio_user.user_id), portfolio_user.session_token)

        test_holding = HoldingIn(portfolio_id=holding_portfolio.portfolio_id, ticker="AAPL")
        created_holding = create_holding(holding_service, auth_service, test_holding, portfolio_user.session_token)
        assert "AAPL" == test_holding.ticker == created_holding.ticker
        assert created_holding.holding_id != None
        assert created_holding.holding_id > 0

        portfolio_holdings = get_portfolio_holdings(holding_service, auth_service, holding_portfolio.portfolio_id, portfolio_user.session_token)
        assert len(portfolio_holdings.holdings) == 1
        assert portfolio_holdings.holdings[0].holding_id == created_holding.holding_id
        assert portfolio_holdings.holdings[0].ticker == created_holding.ticker

    def test_controller_create_holding_auth(self, holding_service, auth_service, user_service, portfolio_service):
        portfolio_user = create_user(user_service, auth_service, UserIn(username="test_user", password="test_pass"))
        wrong_portfolio_user = create_user(user_service, auth_service, UserIn(username="test_user_2", password="test_pass"))

        holding_portfolio = create_portfolio(portfolio_service, auth_service, PortfolioIn(portfolio_name="test_port", user_id=portfolio_user.user_id), portfolio_user.session_token)
        wrong_holding_portfolio = create_portfolio(portfolio_service, auth_service, PortfolioIn(portfolio_name="test_port", user_id=wrong_portfolio_user.user_id), wrong_portfolio_user.session_token)

        test_holding = HoldingIn(portfolio_id=holding_portfolio.portfolio_id, ticker="AAPL")
        
        with pytest.raises(AuthFailed):
            create_holding(holding_service, auth_service, test_holding, wrong_portfolio_user.session_token)

        portfolio_holdings = get_portfolio_holdings(holding_service, auth_service, holding_portfolio.portfolio_id, portfolio_user.session_token)
        assert len(portfolio_holdings.holdings) == 0
        portfolio_holdings = get_portfolio_holdings(holding_service, auth_service, wrong_holding_portfolio.portfolio_id, wrong_portfolio_user.session_token)
        assert len(portfolio_holdings.holdings) == 0
        
    def test_controller_get_holding_auth(self, holding_service, auth_service, user_service, portfolio_service):
        portfolio_user = create_user(user_service, auth_service, UserIn(username="test_user", password="test_pass"))
        wrong_portfolio_user = create_user(user_service, auth_service, UserIn(username="test_user_2", password="test_pass"))

        holding_portfolio = create_portfolio(portfolio_service, auth_service, PortfolioIn(portfolio_name="test_port", user_id=portfolio_user.user_id), portfolio_user.session_token)
        wrong_holding_portfolio = create_portfolio(portfolio_service, auth_service, PortfolioIn(portfolio_name="test_port", user_id=wrong_portfolio_user.user_id), wrong_portfolio_user.session_token)

        test_holding = HoldingIn(portfolio_id=holding_portfolio.portfolio_id, ticker="AAPL")
        create_holding(holding_service, auth_service, test_holding, portfolio_user.session_token)

        with pytest.raises(AuthFailed):
            get_portfolio_holdings(holding_service, auth_service, holding_portfolio.portfolio_id, wrong_portfolio_user.session_token)

        portfolio_holdings = get_portfolio_holdings(holding_service, auth_service, holding_portfolio.portfolio_id, portfolio_user.session_token)
        assert len(portfolio_holdings.holdings) == 1
        portfolio_holdings = get_portfolio_holdings(holding_service, auth_service, wrong_holding_portfolio.portfolio_id, wrong_portfolio_user.session_token)
        assert len(portfolio_holdings.holdings) == 0