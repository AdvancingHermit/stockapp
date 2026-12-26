from sql.auth.auth_queries import load_auth_sql
from services.db.interfaces.auth_interface import DBAuth
from services.db.oracle.oracle_db import OracleDBPool
import uuid

class OracleDBAuth(DBAuth):
    def __init__(self, pool: OracleDBPool):
        super().__init__()
        self.pool = pool

    def create_user_session_token(self, userID: float) -> str | None:
        token = str(uuid.uuid4())
        with self.pool.get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(load_auth_sql("create_usersession"), {
                    "session_token": token,
                    "user_id": userID
                })
                connection.commit()
                return token

    def update_user_session_token(self, userID: float) -> str | None:
        with self.pool.get_connection() as connection:
            with connection.cursor() as cursor:
                new_session_token = str(uuid.uuid4())
                cursor.execute(load_auth_sql("update_usersession"), {
                    "new_token": new_session_token,
                    "user_id": userID
                })
                connection.commit()
                return new_session_token
    
    def auth_user_session_token(self, userID: float, sessionToken: str) -> bool:
        with self.pool.get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(load_auth_sql("auth_user"), {
                        "user_id": userID,
                        "session_token": sessionToken
                })
                return cursor.fetchone() is not None

    def auth_portfolio_session_token(self, portfolioID: float, sessionToken: str) -> bool:
        with self.pool.get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(load_auth_sql("auth_portfolio"), {
                            "portfolio_id": portfolioID,
                            "session_token": sessionToken
                })
                return cursor.fetchone() is not None

    def auth_holding_session_token(self, holdingID: float, sessionToken: str) -> bool:
        with self.pool.get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(load_auth_sql("auth_holding"), {
                                "holding_id": holdingID,
                                "session_token": sessionToken
                })
                return cursor.fetchone() is not None