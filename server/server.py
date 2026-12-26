from datetime import datetime, timezone
from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
import secrets, hashlib

import pandas as pd
import bcrypt
import uuid
import oracledb
from fastapi.responses import JSONResponse
from oracledb.exceptions import IntegrityError

from connect_database import *
from server.models.api import user_models
from server.models.api import holding_models, portfolio_models, stock_models, transaction_models
from stock import get_tickers
from sql.stock.stock_queries import load_stock_sql
from sql.user.user_queries import load_user_sql
from sql.auth.auth_queries import load_auth_sql
from validation import *

from contextlib import asynccontextmanager
from connect_database import pool

@asynccontextmanager
async def lifespan(app):
    yield
    pool.close()

app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/stock/")
async def read_item(tickers: str = Query(..., description='Comma-separated list of tickers')):
    if not tickers:
        return JSONResponse(status_code=400, content={"error": "Tickers are empty"})
    return get_tickers(tickers)

@app.post("/createUser/")
async def create_item(user: user_models.UserIn) -> user_models.UserOut:
    hashed_password = bcrypt.hashpw(user.password.encode('utf-8'), bcrypt.gensalt())
    hashed_password_str = hashed_password.decode('utf-8') 
    token = str(uuid.uuid4())

    try:
        with get_connection() as connection:
            with connection.cursor() as cursor:
                user_id_var = cursor.var(oracledb.NUMBER)

                cursor.execute(load_user_sql("create_user"), {
                    "usernameIn": user.username,
                    "passwordIn": hashed_password_str,
                    "user_id_out": user_id_var
                })

                user_id = int(user_id_var.getvalue()[0])

                cursor.execute(load_auth_sql("create_usersession"), {
                    "session_token": token,
                    "user_id": user_id
                })

                connection.commit()
                return user_models.UserOut(user_id=user_id, username=user.username, session_token=token)
    except IntegrityError as e:
        if "ORA-00001" in str(e):
            return JSONResponse(status_code=400, content={"error": "Username already exists"})
        raise
    print("idk")
    return None 

@app.post("/createPortfolio/")
async def create_item(portfolio: portfolio_models.PortfolioIn, session_token: str):
    with get_connection() as connection:
        with connection.cursor() as cursor:
            if not auth_user_session_token(cursor, portfolio.user_id, session_token):
                return JSONResponse(status_code=400, content={"error": "Wrong Token"})
            
            cursor.execute(load_stock_sql("create_portfolio"), 
                           {"userID": portfolio.user_id, "portfolioName": portfolio.portfolio_name})
            connection.commit()
    
@app.post("/createHolding/")
async def create_item(holding: holding_models.HoldingIn, session_token: str):
    with get_connection() as connection:
        with connection.cursor() as cursor:
            if not auth_portfolio_session_token(cursor, holding.portfolio_id, session_token):
                return JSONResponse(status_code=400, content={"error": "Wrong Token"})
            cursor.execute(load_stock_sql("get_stock_from_ticker"), 
                           {"ticker": holding.ticker})
            row  = cursor.fetchone()
            stock_id = 0

            if row is None:
                stock_id_var = cursor.var(oracledb.NUMBER)
                cursor.execute(load_stock_sql("create_stock"), 
                                {"ticker": holding.ticker, "stockid": stock_id_var})
                stock_id = int(stock_id_var.getvalue()[0])
            else:
                stock_id = row[0]

            cursor.execute(load_stock_sql("create_holding"),
                           {"portfolioID": holding.portfolio_id, "stockID": stock_id})
            connection.commit()
    return holding

@app.post("/createTransaction/")
async def create_item(transaction: transaction_models.TransactionIn, session_token: str):
    print(transaction)
    with get_connection() as connection:
        with connection.cursor() as cursor:
            if not auth_holding_session_token(cursor, transaction.holding_id, session_token):
                return JSONResponse(status_code=400, content={"error": "Wrong Token"})
            
            transaction_date = datetime.fromtimestamp(transaction.transaction_date / 1000, tz=timezone.utc)
            cursor.execute(load_stock_sql("create_transaction"), 
                           {"holdingID": transaction.holding_id, "sharePrice": transaction.share_price, "amount": transaction.amount, "totalPrice": transaction.total_price, "transactionType": transaction.transaction_type, "transactionDate": transaction_date})
            connection.commit()
    return transaction

@app.post("/checkUser/")
async def read_item(user: user_models.UserIn) -> user_models.UserOut:
    print("yo_user", user)
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(load_user_sql("check_user"), 
                           {"usernameIn": user.username})
            row = cursor.fetchone()

            if not row: 
                return {"success": False, "message": "User not found"}

            user_id, hashed_password = row

            if not bcrypt.checkpw(user.password.encode('utf-8'), hashed_password.encode('utf-8')):
                return {"success": False, "message": "Incorrect password"}
            
            new_session_token = str(uuid.uuid4())

            cursor.execute(load_auth_sql("update_usersession"), {
                "new_token": new_session_token,
                "user_id": user_id
            })

            connection.commit()
            print(user_models.UserOut(user_id=user_id, username=user.username, session_token=new_session_token))
            return user_models.UserOut(user_id=user_id, username=user.username, session_token=new_session_token)

@app.get("/getPortfolios/")
async def read_item(user_id: int, session_token: str) -> portfolio_models.PortfoliosOut:
    with get_connection() as connection:
        with connection.cursor() as cursor:
            if not auth_user_session_token(cursor, user_id, session_token):
                return JSONResponse(status_code=400, content={"error": "Wrong Token"})
            cursor.execute(load_stock_sql("get_user_portfolios"), 
                        {"userID": user_id})
            rows = cursor.fetchall()
            portfolios = [
                portfolio_models.PortfolioOut(portfolio_id=portfolio_id, portfolio_name=portfolio_name) for portfolio_id, portfolio_name in rows
            ]
            return portfolio_models.PortfoliosOut(portfolios=portfolios)
    return None

@app.get("/getHoldings/")
async def read_item(portfolio_id: int, session_token: str) -> holding_models.HoldingsOut:
    with get_connection() as connection:
        with connection.cursor() as cursor:
            if not auth_portfolio_session_token(cursor, portfolio_id, session_token):
                return JSONResponse(status_code=400, content={"error": "Wrong Token"})
            cursor.execute(load_stock_sql("get_portfolio_holdings"), 
                          {"portfolioID": portfolio_id})
            rows = cursor.fetchall() 
            holdings = [
                holding_models.HoldingOut(holding_id=holding_id, stock_id=stock_id, ticker=ticker, name=name) for holding_id, stock_id, ticker, name in rows
            ]
            return holding_models.HoldingsOut(holdings=holdings)


@app.get("/getPortfolioTransactions/")
async def get_portfolio_transactions(portfolio_id: int, session_token: str) -> transaction_models.TransactionsOut:
    with get_connection() as connection:
        with connection.cursor() as cursor:
            if not auth_portfolio_session_token(cursor, portfolio_id, session_token):
                return JSONResponse(status_code=400, content={"error": "Wrong Token"})
            cursor.execute(load_stock_sql("get_portfolio_transactions"), 
                           {"portfolioID": portfolio_id})

            rows = cursor.fetchall()
            holdings = [
                transaction_models.TransactionOut(transaction_id=transaction_id, holding_id=holding_id, ticker=ticker, 
                                                  name=name, share_price=share_price, amount=amount, total_price=total_price, 
                                                  transaction_type=transaction_type, transaction_date=transaction_date) 
                for transaction_id, holding_id, ticker, name, share_price, amount, total_price, transaction_type, transaction_date in rows
            ]
            return transaction_models.TransactionsOut(holdings=holdings)