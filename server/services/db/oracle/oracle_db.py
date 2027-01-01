from pathlib import Path
from services.db.interfaces.db_interface import DBPool
import oracledb 
import os
from dotenv import load_dotenv

ENV_PATH = Path(__file__).resolve().parents[3] / ".env"
TEST_ENV_PATH = Path(__file__).resolve().parents[3] / ".test.env"


class OracleDBPool(DBPool):
    def __init__(self):
        super().__init__()
        self.pool = None

    def create_connection(self):
        print("Started DB Conncetion")
        load_dotenv(dotenv_path=ENV_PATH)
        if os.getenv("IS_TEST") == "TRUE":
            self.create_test_connection()
            return
        
        db_wallet_path = os.getenv("ORACLE_DB_WALLETPATH")
        db_user = os.getenv("ORACLE_DB_USER")
        db_password = os.getenv("ORACLE_DB_PASSWORD")
        db_dsn = os.getenv("ORACLE_DB_DSN")
        db_wallet_password = os.getenv("ORACLE_DB_WALLETPASSWORD")
        self.pool = oracledb.create_pool(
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
        with self.get_connection():
            print("Conncetion Complete")

    def create_test_connection(self):
        load_dotenv(dotenv_path=TEST_ENV_PATH)
        db_user = os.getenv("TEST_ORACLE_DB_USER")
        db_user_pass = os.getenv("TEST_ORACLE_DB_USERPASSWORD")
        db_dsn = os.getenv("TEST_ORACLE_DSN")
        self.pool = oracledb.create_pool(
            user=db_user,
            password=db_user_pass,
            dsn=db_dsn,
            min=1,
            max=5,
            increment=1,
            ping_interval=60,
            tcp_connect_timeout=10,
            retry_count=3,
            retry_delay=1,
        )
        with self.get_connection():
            print("Test Conncetion Complete")

    def close_connection(self):
        if self.pool:
            self.pool.close()

    def get_connection(self):
        return self.pool.acquire()