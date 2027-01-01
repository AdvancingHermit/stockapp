import pytest
from services.db.oracle.oracle_db import OracleDBPool
from services.db.oracle.users import OracleUserDB
from services.db.oracle.auth import OracleDBAuth

@pytest.fixture(scope="session")
def oracle_db_pool():
    pool = OracleDBPool()
    pool.create_test_connection()
    yield pool
    pool.close_connection()

@pytest.fixture(scope="session")
def test_user_service(oracle_db_pool):
    user_service = OracleUserDB(oracle_db_pool)
    return user_service

@pytest.fixture(scope="session")
def test_auth_service(oracle_db_pool):
    auth_service = OracleDBAuth(oracle_db_pool)
    return auth_service


@pytest.fixture(autouse=True)
def reset_db(oracle_db_pool):
    tables = [
        "TRANSACTIONS",
        "HOLDINGS",
        "PORTFOLIOS",
        "USERSESSIONS",
        "STOCKS",
        "USERS",
    ]
    with oracle_db_pool.get_connection() as connection:
        with connection.cursor() as cursor:
            for table in tables:
                cursor.execute(f"DELETE FROM {table}")
        connection.commit()