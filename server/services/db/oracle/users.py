from services.db.interfaces.user_interface import UserDB, DBUserIn, DBUserToCheckOut, DBUserOut
from services.db.oracle.oracle_db import OracleDBPool
from sql.user.user_queries import load_user_sql
import oracledb
from exceptions import UsernameAlreadyExists, WrongCredentials

class OracleUserDB(UserDB):
    def __init__(self, oracle_pool: OracleDBPool):
        super().__init__()
        self.pool = oracle_pool
           
    def create_user(self, new_user: DBUserIn) -> DBUserOut:
        with self.pool.get_connection() as connection:
            with connection.cursor() as cursor:
                user_id_var = cursor.var(oracledb.NUMBER)

                try:
                    cursor.execute(load_user_sql("create_user"), {
                        "usernameIn": new_user.username,
                        "passwordIn": new_user.hashed_password,
                        "user_id_out": user_id_var
                    })
                except oracledb.IntegrityError as e:
                    if "ORA-00001" in str(e):
                        raise UsernameAlreadyExists()
                    raise
                
                user_id = int(user_id_var.getvalue()[0])
                connection.commit()
                return DBUserOut(user_id=user_id, username=new_user.username)

    def get_user(self, username: str) -> DBUserToCheckOut:
        with self.pool.get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(load_user_sql("check_user"), {"usernameIn": username})
                row = cursor.fetchone()
    
                if not row: 
                    raise WrongCredentials()
    
                user_id, hashed_password = row
                return DBUserToCheckOut(user_id=user_id, username=username, hashed_password=hashed_password)