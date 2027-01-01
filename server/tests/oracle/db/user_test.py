import pytest
from exceptions import UsernameAlreadyExists, WrongCredentials
from services.db.interfaces.user_interface import DBUserIn
from services.db.oracle.users import OracleUserDB

class TestUserClass:
    def test_create_and_check_user(self, oracle_db_pool):
        user_service_db = OracleUserDB(oracle_db_pool)

        test_user = DBUserIn(username="test_user_in", hashed_password="test_pass_hashed_in")
        new_db_user = user_service_db.create_user(test_user)
        assert "test_user_in" == test_user.username == new_db_user.username
        assert new_db_user.user_id != None
        assert new_db_user.user_id > 0

        user_in_db = user_service_db.get_user(test_user.username)
        assert user_in_db.username == test_user.username
        assert user_in_db.user_id == new_db_user.user_id
        assert user_in_db.hashed_password == test_user.hashed_password

    def test_duplicate_username(self, oracle_db_pool):
        user_service_db = OracleUserDB(oracle_db_pool)
        
        test_user1 = DBUserIn(username="duplicate_user", hashed_password="duplicate_user_hashed_pass")
        user_service_db.create_user(test_user1)

        test_user2 = DBUserIn(username="duplicate_user", hashed_password="duplicate_user_hashed_pass2")
        with pytest.raises(UsernameAlreadyExists):
            user_service_db.create_user(test_user2)

    def test_username_not_found(self, oracle_db_pool):
        user_service_db = OracleUserDB(oracle_db_pool)
        
        test_user1 = DBUserIn(username="duplicate_user", hashed_password="duplicate_user_hashed_pass")
        user_service_db.create_user(test_user1)
        user_service_db.get_user(test_user1.username)

        with pytest.raises(WrongCredentials):
            user_service_db.get_user("should_raise")