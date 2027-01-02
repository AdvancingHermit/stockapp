import pytest
from controllers.portfolio_controller import create_portfolio, get_user_portfolios, PortfolioIn
from tests.controllers.helpers import create_user, UserIn
from exceptions import AuthFailed

class TestPortfolioControllerClass:
    def test_controller_create_and_get_portfolio(self, portfolio_service, auth_service, user_service):
        portfolio_user = create_user(user_service, auth_service, UserIn(username="test_user", password="test_pass"))

        test_portfolio = PortfolioIn(portfolio_name="test_port", user_id=portfolio_user.user_id)
        created_portfolio = create_portfolio(portfolio_service, auth_service, test_portfolio, portfolio_user.session_token)
        assert "test_port" == test_portfolio.portfolio_name == created_portfolio.portfolio_name
        assert created_portfolio.portfolio_id != None
        assert created_portfolio.portfolio_id > 0

        user_portfolios = get_user_portfolios(portfolio_service, auth_service, portfolio_user.user_id, portfolio_user.session_token)
        assert len(user_portfolios.portfolios) == 1
        assert user_portfolios.portfolios[0].portfolio_id == created_portfolio.portfolio_id
        assert user_portfolios.portfolios[0].portfolio_name == created_portfolio.portfolio_name

    def test_controller_create_portfolio_auth(self, portfolio_service, auth_service, user_service):
        portfolio_user = create_user(user_service, auth_service, UserIn(username="test_user", password="test_pass"))
        wrong_portfolio_user = create_user(user_service, auth_service, UserIn(username="test_user_2", password="test_pass"))

        test_portfolio = PortfolioIn(portfolio_name="test_port", user_id=portfolio_user.user_id)
        
        with pytest.raises(AuthFailed):
            create_portfolio(portfolio_service, auth_service, test_portfolio, wrong_portfolio_user.session_token)

        user_portfolios = get_user_portfolios(portfolio_service, auth_service, portfolio_user.user_id, portfolio_user.session_token)
        assert len(user_portfolios.portfolios) == 0
        user_portfolios = get_user_portfolios(portfolio_service, auth_service, wrong_portfolio_user.user_id, wrong_portfolio_user.session_token)
        assert len(user_portfolios.portfolios) == 0
        
    def test_controller_get_portfolio_auth(self, portfolio_service, auth_service, user_service):
        portfolio_user = create_user(user_service, auth_service, UserIn(username="test_user", password="test_pass"))
        wrong_portfolio_user = create_user(user_service, auth_service, UserIn(username="test_user_2", password="test_pass"))

        test_portfolio = PortfolioIn(portfolio_name="test_port", user_id=portfolio_user.user_id)
        create_portfolio(portfolio_service, auth_service, test_portfolio, portfolio_user.session_token)

        with pytest.raises(AuthFailed):
            user_portfolios = get_user_portfolios(portfolio_service, auth_service, portfolio_user.user_id, wrong_portfolio_user.session_token)

        user_portfolios = get_user_portfolios(portfolio_service, auth_service, portfolio_user.user_id, portfolio_user.session_token)
        assert len(user_portfolios.portfolios) == 1
        user_portfolios = get_user_portfolios(portfolio_service, auth_service, wrong_portfolio_user.user_id, wrong_portfolio_user.session_token)
        assert len(user_portfolios.portfolios) == 0