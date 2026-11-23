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
from stock import get_tickers
from sql.stock.stock_queries import load_stock_sql
from sql.user.user_queries import load_user_sql
from sql.auth.auth_queries import load_auth_sql
from models import user_model, portfolio_model, stock_model, transaction_model, holding_model
from validation import *
from helpers import stringsToJSON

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
async def create_item(user: user_model.User):
    hashed_password = bcrypt.hashpw(user.password.encode('utf-8'), bcrypt.gensalt())
    hashed_password_str = hashed_password.decode('utf-8') 
    token = secrets.token_urlsafe(32)
    token_hash = hashlib.sha256(token.encode()).hexdigest()

    print(user)
    print(user.username, user.password)

    try:
        with get_connection() as connection:
            with connection.cursor() as cursor:
                print(user)
                
                user_id_var = cursor.var(oracledb.NUMBER)

                cursor.execute(load_user_sql("create_user"), {
                    "usernameIn": user.username,
                    "passwordIn": hashed_password_str,
                    "user_id_out": user_id_var
                })

                user_id = int(user_id_var.getvalue()[0])

                cursor.execute(load_auth_sql("create_usersession"), {
                    "session_token": token_hash,
                    "user_id": user_id
                })

                connection.commit()
        print({"user_id": user_id, "username": user.username, "token": token})
        return {"user_id": user_id, "username": user.username, "token": token}
    except IntegrityError as e:
        if "ORA-00001" in str(e):
            return JSONResponse(status_code=400, content={"error": "Username already exists"})
        raise
    print("idk")
    return None 

@app.post("/createPortfolio/")
async def create_item(portfolio: portfolio_model.Portfolio, sessionToken: str):
    print(portfolio)
    print(sessionToken)
    if not validate_token(portfolio.userID, sessionToken):
        return JSONResponse(status_code=400, content={"error": "Wrong Token"})
    with get_connection() as connection:
        with connection.cursor() as cursor:
            print(portfolio)
            cursor.execute(load_stock_sql("create_portfolio"), 
                           {"userID": portfolio.userID, "portfolioName": portfolio.portfolioName})
            connection.commit()
    return portfolio
    
@app.post("/createHolding/")
async def create_item(holding: holding_model.Holding, sessionToken: str):
    if not validate_portfolio(holding.portfolioID, sessionToken):
        return JSONResponse(status_code=400, content={"error": "Wrong Token"})
    print("YO")
    print(holding)
    with get_connection() as connection:
        with connection.cursor() as cursor:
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
                           {"portfolioID": holding.portfolioID, "stockID": stock_id})
            connection.commit()
    return holding

@app.post("/createTransaction/")
async def create_item(transaction: transaction_model.Transaction, sessionToken: str):
    if not validate_stock(transaction.stockID, sessionToken):
        return JSONResponse(status_code=400, content={"error": "Wrong Token"})
    print(transaction)
    with get_connection() as connection:
        with connection.cursor() as cursor:
            print(transaction)
            cursor.execute(load_stock_sql("create_transaction"), 
                           {"stockID": transaction.stockID, "sharePrice": transaction.sharePrice, "amount": transaction.amount, "totalPrice": transaction.totalPrice, "transactionType": transaction.transactionType, "transactionDate": transaction.transactionDate})
            connection.commit()
    return transaction

@app.get("/checkUser/")
async def read_item(username: str, password: str):
    with get_connection() as connection:
        with connection.cursor() as cursor:
            print(username, password)
            cursor.execute(load_user_sql("check_user"), 
                           {"usernameIn": username})
            row = cursor.fetchone()

            if not row: 
                return {"success": False, "message": "User not found"}

            user_id, hashed_password = row

            if not bcrypt.checkpw(password.encode('utf-8'), hashed_password.encode('utf-8')):
                return {"success": False, "message": "Incorrect password"}
            
            new_session_token = str(uuid.uuid4())

            cursor.execute(load_auth_sql("update_usersession"), {
                "new_token": new_session_token,
                "user_id": user_id
            })

            connection.commit()

            return stringsToJSON(["user_id", "session_token"], [str(user_id), new_session_token])

@app.get("/getPortfolios/")
async def read_item(userID: int, sessionToken: str):
    if not validate_token(userID, sessionToken):
        return JSONResponse(status_code=400, content={"error": "Wrong Token"})
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(load_stock_sql("get_user_portfolios"), 
                        {"userID": userID})
            res = cursor.fetchall()
            df = pd.DataFrame(data=res, columns=['id', 'name'])
            return df.to_json(orient="records")
    return None

@app.get("/getHoldings/")
async def read_item(portfolioID: int, sessionToken: str):
    print("Made it jojo")
    if not validate_portfolio(portfolioID, sessionToken):
        return JSONResponse(status_code=400, content={"error": "Wrong Token"})
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(load_stock_sql("get_portfolio_holdings"), 
                          {"portfolioID": portfolioID})
            res = cursor.fetchall()
            df = pd.DataFrame(data=res, columns=['HOLDING_ID', 'STOCK_ID', 'TICKER', 'NAME'])
    print(df)
    #return df.to_json(index=False1
    COLUMNS = ["holding_id", "stock_id", "ticker", "name"]
    list_ob = [dict(zip(COLUMNS, row)) for row in res]
    print(list_ob)
    print({"holdings": list_ob})
    return {"holdings": list_ob}
        
@app.get("/getTransactions/{holdingID}")
async def read_item(holdingID: int, sessionToken: str):
    if not validate_stock(holdingID, sessionToken):
        return JSONResponse(status_code=400, content={"error": "Wrong Token"})
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(load_stock_sql("get_holdings_transactions"), 
                        {"holdingID": holdingID})
            res = cursor.fetchall()
            df = pd.DataFrame(data=res, columns=['TRANSACTION_ID', 'SHARE_PRICE', 'AMOUNT', 'TOTAL_PRICE', 'TRANSACTION_TYPE', 'TRANSACTION_DATE'])
    return df.to_json(index=False)


@app.get("/getPortfolioTransactions/")
async def get_portfolio_transactions(portfolioID: int, sessionToken: str):
    if not validate_portfolio(portfolioID, sessionToken):
        return JSONResponse(status_code=400, content={"error": "Wrong Token"})

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(load_stock_sql("get_portfolio_transactions"), 
                           {"portfolioID": portfolioID})

            rows = cursor.fetchall()

    df = pd.DataFrame(data=rows, columns=["TRANSACTION_ID", "NAME", "TICKER", "SHARE_PRICE", "AMOUNT", "TOTAL_PRICE", "TRANSACTION_TYPE", "TRANSACTION_DATE"])

    grouped_json = (
        df
        .groupby("TICKER")
        .apply(lambda sub: sub.to_dict(orient="records"))
        .to_json()
    )

    return grouped_json