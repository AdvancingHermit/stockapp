import oracledb 
import os
from dotenv import load_dotenv

load_dotenv()

db_wallet_path = os.getenv("DB_WALLETPATH")
db_user = os.getenv("DB_USER")
db_password = os.getenv("DB_PASSWORD")
db_dsn = os.getenv("DB_DSN")
db_wallet_password = os.getenv("DB_WALLETPASSWORD")

pool = oracledb.create_pool(
    user=db_user,
    password=db_password,
    dsn=db_dsn,
    config_dir=db_wallet_path,
    wallet_location=db_wallet_path,
    wallet_password=db_wallet_password,
    min=1,
    max=5,
    increment=1,
    ping_interval=60,
    tcp_connect_timeout=10,
    retry_count=3,
    retry_delay=1,
)

def get_connection():
    return pool.acquire()