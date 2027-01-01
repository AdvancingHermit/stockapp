from typing import Annotated
from fastapi import FastAPI, Request, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from models.api import ticker_price_models, user_models, holding_models, portfolio_models, transaction_models
from contextlib import asynccontextmanager

from services.stock.interfaces import ticker_prices
from services.db.interfaces import db_interface, user_interface, auth_interface, portfolio_interface, holding_interface, transaction_interface

from services.stock.yahooquery.ticker_prices import YQueryTickerPrices
from services.db.oracle.oracle_db import OracleDBPool
from services.db.oracle import users, auth, portfolios, holdings, transactions
from controllers import ticker_controller, user_controller, portfolio_controller, holdings_controller, transaction_controller
from exceptions import BaseAppException

def on_startup() -> tuple[ticker_prices.TickerPrices, db_interface.DBPool, user_interface.UserDB, auth_interface.DBAuth, portfolio_interface.PortfolioDB, holding_interface.HoldingDB, transaction_interface.TransactionDB]:
    ticker_service = YQueryTickerPrices()

    db_pool = OracleDBPool()
    
    user_db_service = users.OracleUserDB(db_pool)
    auth_db_service = auth.OracleDBAuth(db_pool)
    portfolio_db_service = portfolios.OraclePortfolioDB(db_pool)
    holding_db_service = holdings.OracleHoldingDB(db_pool)
    transaction_db_service = transactions.OracleTransactionDB(db_pool)

    return ticker_service, db_pool, user_db_service, auth_db_service, portfolio_db_service, holding_db_service, transaction_db_service 
    
ticker_service, db_pool, user_db_service, auth_db_service, portfolio_db_service, holding_db_service, transaction_db_service = on_startup()

@asynccontextmanager
async def lifespan(app):
    db_pool.create_connection()
    yield
    db_pool.close_connection()

app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

bearer_scheme = HTTPBearer()
def get_session_token(credentials: Annotated[HTTPAuthorizationCredentials, Depends(bearer_scheme)]) -> str:
    return credentials.credentials

@app.exception_handler(BaseAppException)
async def app_exception_handler(request: Request, exc: BaseAppException):
    return JSONResponse(
        status_code=exc.status_code,
        content={"message": f"{exc.message}"},
    )


@app.post("/stock/")
async def get_ticker_prices(tickers: ticker_price_models.TickersPriceIn) -> ticker_price_models.TickerPricesOut:
    result = ticker_controller.get_ticker_prices(ticker_service, tickers)
    return result

@app.post("/createUser/")
async def create_user(user: user_models.UserIn) -> user_models.UserOut:
    result = user_controller.create_user(user_db_service, auth_db_service, user)
    return result

@app.post("/createPortfolio/")
async def create_portfolio(portfolio: portfolio_models.PortfolioIn, session_token: Annotated[str, Depends(get_session_token)]) -> portfolio_models.PortfolioOut:
    result = portfolio_controller.create_portfolio(portfolio_db_service, auth_db_service, portfolio, session_token)
    return result

@app.post("/createHolding/")
async def create_holding(holding: holding_models.HoldingIn, session_token: Annotated[str, Depends(get_session_token)]) -> holding_models.HoldingOut:
    result = holdings_controller.create_holding(holding_db_service, auth_db_service, holding, session_token)
    return result

@app.post("/createTransaction/")
async def create_transaction(transaction: transaction_models.TransactionIn, session_token: Annotated[str, Depends(get_session_token)]) -> transaction_models.TransactionOut:
    result = transaction_controller.create_transaction(transaction_db_service, auth_db_service, transaction, session_token)
    return result

@app.post("/checkUser/")
async def check_user(user: user_models.UserToCheck) -> user_models.UserOut:
    result = user_controller.check_user(user_db_service, auth_db_service, user)
    return result

@app.get("/getPortfolios/")
async def get_portfolios(user_id: int, session_token: Annotated[str, Depends(get_session_token)]) -> portfolio_models.PortfoliosOut:
    result = portfolio_controller.get_user_portfolios(portfolio_db_service, auth_db_service, user_id, session_token)
    return result

@app.get("/getHoldings/")
async def get_holdings(portfolio_id: int, session_token: Annotated[str, Depends(get_session_token)]) -> holding_models.HoldingsOut:
    result = holdings_controller.get_portfolio_holdings(holding_db_service, auth_db_service, portfolio_id, session_token)
    return result

@app.get("/getPortfolioTransactions/")
async def get_transactions(portfolio_id: int, session_token: Annotated[str, Depends(get_session_token)]) -> transaction_models.TransactionsOut:
    result = transaction_controller.get_portfolio_transactions(transaction_db_service, auth_db_service, portfolio_id, session_token)
    return result