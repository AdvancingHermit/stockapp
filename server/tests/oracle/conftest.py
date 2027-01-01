import pytest
from services.db.oracle.oracle_db import OracleDBPool

@pytest.fixture(scope="session")
def oracle_db_pool():
    pool = OracleDBPool()
    pool.create_test_connection()
    yield pool
    pool.close_connection()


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