import pytest
from services.db.oracle.auth import OracleDBAuth
from tests.oracle.helpers import create_test_user, create_test_portfolio, create_test_holding

class TestOracleUsersessionClass:
    def test_oracle_create_and_update_usersession(self, oracle_db_pool):
        auth_service_db = OracleDBAuth(oracle_db_pool)

        auth_user = create_test_user(oracle_db_pool, "auth_user")
        created_user_session = auth_service_db.create_user_session_token(auth_user.user_id)
        assert created_user_session != None
        assert created_user_session != ""
        
        updated_user_session = auth_service_db.update_user_session_token(auth_user.user_id)
        assert updated_user_session != None
        assert updated_user_session != ""
        assert created_user_session != updated_user_session

    def test_oracle_user_auth(self, oracle_db_pool):
        auth_service_db = OracleDBAuth(oracle_db_pool)
        auth_user = create_test_user(oracle_db_pool, "auth_user")
        created_user_session = auth_service_db.create_user_session_token(auth_user.user_id)
        assert auth_service_db.auth_user_session_token(auth_user.user_id, created_user_session)

        should_not_auth_user = create_test_user(oracle_db_pool, "should_not_auth_user")
        second_created_user_session = auth_service_db.create_user_session_token(should_not_auth_user.user_id)
        assert auth_service_db.auth_user_session_token(should_not_auth_user.user_id, second_created_user_session)
        assert not auth_service_db.auth_user_session_token(auth_user.user_id, second_created_user_session)
        assert not auth_service_db.auth_user_session_token(should_not_auth_user.user_id, created_user_session)

    def test_oracle_old_token_stops_working(self, oracle_db_pool):
        auth_service_db = OracleDBAuth(oracle_db_pool)
        auth_user = create_test_user(oracle_db_pool, "auth_user")
        first_user_session = auth_service_db.create_user_session_token(auth_user.user_id)
        assert auth_service_db.auth_user_session_token(auth_user.user_id, first_user_session)

        second_user_session = auth_service_db.update_user_session_token(auth_user.user_id)
        assert not auth_service_db.auth_user_session_token(auth_user.user_id, first_user_session)
        assert auth_service_db.auth_user_session_token(auth_user.user_id, second_user_session)

    def test_oracle_portfolio_auth(self, oracle_db_pool):
        auth_service_db = OracleDBAuth(oracle_db_pool)
        auth_user = create_test_user(oracle_db_pool, "auth_user")
        created_user_session = auth_service_db.create_user_session_token(auth_user.user_id)
        auth_portfolio = create_test_portfolio(oracle_db_pool, auth_user.user_id, "auth_port")

        should_not_auth_user = create_test_user(oracle_db_pool, "should_not_auth_user")
        second_created_user_session = auth_service_db.create_user_session_token(should_not_auth_user.user_id)
        assert auth_service_db.auth_portfolio_session_token(auth_portfolio.portfolio_id, created_user_session)
        assert not auth_service_db.auth_portfolio_session_token(auth_portfolio.portfolio_id, second_created_user_session)

    def test_oracle_holding_auth(self, oracle_db_pool):
        auth_service_db = OracleDBAuth(oracle_db_pool)
        auth_user = create_test_user(oracle_db_pool, "auth_user")
        created_user_session = auth_service_db.create_user_session_token(auth_user.user_id)
        auth_portfolio = create_test_portfolio(oracle_db_pool, auth_user.user_id, "auth_port")
        auth_holding = create_test_holding(oracle_db_pool, auth_portfolio.portfolio_id, "AAPL")

        should_not_auth_user = create_test_user(oracle_db_pool, "should_not_auth_user")
        second_created_user_session = auth_service_db.create_user_session_token(should_not_auth_user.user_id)
        assert auth_service_db.auth_holding_session_token(auth_holding.holding_id, created_user_session)
        assert not auth_service_db.auth_holding_session_token(auth_holding.holding_id, second_created_user_session)
