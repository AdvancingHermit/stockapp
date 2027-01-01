from services.db.interfaces.user_interface import DBUserIn, DBUserOut
from services.db.oracle.oracle_db import OracleDBPool
from services.db.oracle.users import OracleUserDB

def create_test_user(oracle_db_pool: OracleDBPool, username: str) -> DBUserOut:
    user_service_db = OracleUserDB(oracle_db_pool)
    test_user = DBUserIn(username=username, hashed_password="test_pass_hashed_in")
    return user_service_db.create_user(test_user)