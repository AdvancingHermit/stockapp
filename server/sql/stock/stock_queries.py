from functools import cache
from pathlib import Path

SQL_DIR = Path(__file__).resolve().parent

@cache
def load_stock_sql(name: str) -> str:
    return (SQL_DIR / f"{name}.sql").read_text(encoding="utf-8").strip().rstrip(";")