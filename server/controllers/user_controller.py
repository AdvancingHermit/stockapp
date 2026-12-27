from models.api.user_models import UserIn, UserToCheck, UserOut
from services.db.interfaces.user_interface import UserDB, DBUserIn
from services.db.interfaces.auth_interface import DBAuth
import bcrypt
from exceptions import WrongCredentials

def create_user(user_db_service: UserDB, auth_db_service: DBAuth, new_user: UserIn) -> UserOut:
    hashed_password = bcrypt.hashpw(new_user.password.encode('utf-8'), bcrypt.gensalt())
    hashed_password_str = hashed_password.decode('utf-8')

    db_user_in = DBUserIn(username=new_user.username, hashed_password=hashed_password_str)
    new_db_user = user_db_service.create_user(new_user=db_user_in)
    user_token = auth_db_service.create_user_session_token(new_db_user.user_id)

    return UserOut(user_id=new_db_user.user_id, username=new_user.username, session_token=user_token)

def check_user(user_db_service: UserDB, auth_db_service: DBAuth, user_to_check: UserToCheck) -> UserOut:
    db_user = user_db_service.get_user(username=user_to_check.username)

    if not bcrypt.checkpw(user_to_check.password.encode('utf-8'), db_user.hashed_password.encode('utf-8')):
        raise WrongCredentials()

    user_token = auth_db_service.update_user_session_token(db_user.user_id)

    return UserOut(user_id=db_user.user_id, username=db_user.username, session_token=user_token)
