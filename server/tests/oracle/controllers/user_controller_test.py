import pytest
from exceptions import UsernameAlreadyExists, WrongCredentials
from controllers.user_controller import create_user, check_user, UserIn, UserToCheck

class TestUserControllerClass:
    def test_controller_create_and_check_user(self, test_user_service, test_auth_service):
        test_user = UserIn(username="test_user_in", password="test_pass_in")
        new_user = create_user(test_user_service, test_auth_service, test_user)
        assert "test_user_in" == test_user.username == new_user.username
        assert new_user.user_id != None
        assert new_user.user_id > 0
        assert test_auth_service.auth_user_session_token(new_user.user_id, new_user.session_token)
        assert test_user_service.get_user(test_user.username).hashed_password != test_user.password

        to_check_user = UserToCheck(username=test_user.username, password=test_user.password)
        checked_user = check_user(test_user_service, test_auth_service, to_check_user)
        assert checked_user.username == new_user.username
        assert checked_user.user_id == new_user.user_id
        assert test_auth_service.auth_user_session_token(checked_user.user_id, checked_user.session_token)
        assert not test_auth_service.auth_user_session_token(checked_user.user_id, new_user.session_token)

    def test_controller_duplicate_username(self, test_user_service, test_auth_service):
        test_user1 = UserIn(username="duplicate_user", password="duplicate_user_pass")
        create_user(test_user_service, test_auth_service, test_user1)

        test_user2 = UserIn(username="duplicate_user", password="duplicate_user_pass_2")
        with pytest.raises(UsernameAlreadyExists):
            create_user(test_user_service, test_auth_service, test_user2)

    def test_controller_username_not_found(self, test_user_service, test_auth_service):
        test_user = UserIn(username="new_user", password="new_user_pass")
        create_user(test_user_service, test_auth_service, test_user)
        to_check_user = UserToCheck(username="should_raise", password=test_user.password)

        with pytest.raises(WrongCredentials):
            check_user(test_user_service, test_auth_service, to_check_user)

    def test_controller_wrong_password(self, test_user_service, test_auth_service):
        test_user = UserIn(username="new_user", password="new_user_pass")
        create_user(test_user_service, test_auth_service, test_user)
        to_check_user = UserToCheck(username=test_user.username, password="wrong")

        with pytest.raises(WrongCredentials):
            check_user(test_user_service, test_auth_service, to_check_user)