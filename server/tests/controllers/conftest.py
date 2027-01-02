import pytest
from dataclasses import dataclass
from collections.abc import Callable

from services.db.interfaces.db_interface import DBPool
from services.db.interfaces.user_interface import UserDB
from services.db.interfaces.auth_interface import DBAuth
from services.db.interfaces.portfolio_interface import PortfolioDB
from services.db.interfaces.holding_interface import HoldingDB
from services.db.interfaces.transaction_interface import TransactionDB

from services.db.oracle.oracle_db import OracleDBPool
from services.db.oracle.users import OracleUserDB
from services.db.oracle.auth import OracleDBAuth
from services.db.oracle.portfolios import OraclePortfolioDB
from services.db.oracle.holdings import OracleHoldingDB
from services.db.oracle.transactions import OracleTransactionDB

@dataclass
class DBService:
    pool: DBPool
    user: UserDB
    auth: DBAuth
    portfolio: PortfolioDB
    holding: HoldingDB
    transaction: TransactionDB
    reset: Callable[[], None]


def _make_oracle_backend():
    pool = OracleDBPool()
    pool.create_test_connection()

    def reset():
        tables = ["TRANSACTIONS", "HOLDINGS", "PORTFOLIOS", "USERSESSIONS", "STOCKS", "USERS"]
        with pool.get_connection() as connection:
            with connection.cursor() as cursor:
                for table in tables:
                    cursor.execute(f"DELETE FROM {table}")
            connection.commit()

    service = DBService(
        pool=pool,
        user=OracleUserDB(pool),
        auth=OracleDBAuth(pool),
        portfolio=OraclePortfolioDB(pool),
        holding=OracleHoldingDB(pool),
        transaction=OracleTransactionDB(pool),
        reset=reset
    )
    return service

@pytest.fixture(scope="session", params=["oracle"])
def db_service(request):
    if request.param == "oracle":
        service = _make_oracle_backend()

    yield service
    service.pool.close_connection()

@pytest.fixture(autouse=True)
def reset_service(db_service):
    db_service.reset()

@pytest.fixture(scope="session")
def user_service(db_service) -> UserDB:
    return db_service.user

@pytest.fixture(scope="session")
def auth_service(db_service) -> DBAuth:
    return db_service.auth

@pytest.fixture(scope="session")
def portfolio_service(db_service) -> PortfolioDB:
    return db_service.portfolio

@pytest.fixture(scope="session")
def holding_service(db_service) -> HoldingDB:
    return db_service.holding

@pytest.fixture(scope="session")
def transaction_service(db_service) -> TransactionDB:
    return db_service.transaction