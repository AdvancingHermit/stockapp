from connect_database import get_connection
from sql.auth.auth_queries import load_auth_sql
from oracledb import Cursor

def auth_user_session_token(cursor: Cursor, userID, sessionToken):
    cursor.execute(load_auth_sql("auth_user"), {
            "user_id": userID,
            "session_token": sessionToken
    })
    return cursor.fetchone() is not None

def auth_portfolio_session_token(cursor: Cursor, portfolioID, sessionToken):
    cursor.execute(load_auth_sql("auth_portfolio"), {
                "portfolio_id": portfolioID,
                "session_token": sessionToken
    })
    return cursor.fetchone() is not None

def auth_holding_session_token(cursor: Cursor, holdingID, sessionToken):
    cursor.execute(load_auth_sql("auth_holding"), {
                    "holding_id": holdingID,
                    "session_token": sessionToken
    })
    return cursor.fetchone() is not None