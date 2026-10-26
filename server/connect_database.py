import oracledb 
import os
from dotenv import load_dotenv

load_dotenv()

db_wallet_path = os.getenv("DB_WALLETPATH")
db_user = os.getenv("DB_USER")
db_password = os.getenv("DB_PASSWORD")
db_dsn = os.getenv("DB_DSN")

def get_connection():
    return oracledb.connect(
        user=db_user,
        password=db_password,
        dsn=db_dsn,
        config_dir=db_wallet_path
    )