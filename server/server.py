from fastapi import FastAPI, Query

from stringJSON import *
from fastapi.middleware.cors import CORSMiddleware

import pandas as pd
import bcrypt
import uuid
import binascii
import oracledb
from fastapi.responses import JSONResponse
from oracledb.exceptions import IntegrityError

from connect_database import *
from stock import get_tickers
from sql.stock.stock_queries import load_stock_sql
from sql.user.user_queries import load_user_sql
from sql.auth.auth_queries import load_auth_sql
from models import user_model, portfolio_model, stock_model, transaction_model 
from validation import *
from helpers import stringsToJSON

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/stock/")
async def read_item(tickers: str = Query(..., description='Comma-separated list of tickers')):
    formattedString = tickers.replace(",", " ")
    return get_tickers(formattedString)

@app.post("/createUser/")
async def create_item(user: user_model.User):
    try:
        with get_connection() as connection:
            with connection.cursor() as cursor:
                hashed_password = bcrypt.hashpw(user.password.encode('utf-8'), bcrypt.gensalt())
                hashed_password_str = hashed_password.decode('utf-8') 
                user_id_var = cursor.var(oracledb.NUMBER)

                cursor.execute(load_user_sql("create_user"), {
                    "usernameIn": user.username,
                    "passwordIn": hashed_password_str,
                    "user_id_out": user_id_var
                })

                user_id = user_id_var.getvalue()[0]

                session_id = str(uuid.uuid4())
                session_token = str(uuid.uuid4())

                cursor.execute(load_auth_sql("create_usersession"), {
                    "session_id": session_id,
                    "session_token": session_token,
                    "user_id": user_id
                })

                connection.commit()
        return user
    except IntegrityError as e:
        if "ORA-00001" in str(e):
            return JSONResponse(status_code=400, content={"error": "Username already exists"})
        raise

@app.post("/createPortfolio/")
async def create_item(portfolio: portfolio_model.Portfolio, sessionToken: str):
    if not validate_token(portfolio.userID, sessionToken):
        return JSONResponse(status_code=400, content={"error": "Wrong Token"})
    with get_connection() as connection:
        with connection.cursor() as cursor:
            print(portfolio)
            cursor.execute(load_stock_sql("create_portfolio"), 
                           {"userID": portfolio.userID, "portfolioName": portfolio.portfolioName})
            connection.commit()
    return portfolio
    
@app.post("/createStock/")
async def create_item(stock: stock_model.Stock, sessionToken: str):
    if not validate_portfolio(stock.portfolioID, sessionToken):
        return JSONResponse(status_code=400, content={"error": "Wrong Token"})
    print("YO")
    print(stock)
    with get_connection() as connection:
        with connection.cursor() as cursor:
            print(stock)
            cursor.execute(load_stock_sql("create_userstock"), 
                           {"portfolioID": stock.portfolioID, "TICKER": stock.ticker})
            connection.commit()
    return stock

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

@app.get("/getPortfolios/{userID}")
async def read_item(userID: int, sessionToken: str):
    if not validate_token(userID, sessionToken):
        return JSONResponse(status_code=400, content={"error": "Wrong Token"})
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(load_stock_sql("get_user_portfolios"), 
                        {"userID": userID})
            res = cursor.fetchall()
            df = pd.DataFrame(data=res, columns=['Portfolio_ID', 'Portfolio_Name'])
    return df.to_json(index=False)

@app.get("/getStocks/{portfolioID}")
async def read_item(portfolioID: int, sessionToken: str):
    if not validate_portfolio(portfolioID, sessionToken):
        return JSONResponse(status_code=400, content={"error": "Wrong Token"})
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(load_stock_sql("get_portfolio_userstocks"), 
                        {"PortfolioID": portfolioID})
            res = cursor.fetchall()
            df = pd.DataFrame(data=res, columns=['Stock_ID', 'Ticker'])
    print(df)
    return df.to_json(index=False)
        
@app.get("/getTransactions/{stockID}")
async def read_item(stockID: int, sessionToken: str):
    if not validate_stock(stockID, sessionToken):
        return JSONResponse(status_code=400, content={"error": "Wrong Token"})
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(load_stock_sql("get_userstock_transactions"), 
                        {"stockID": stockID})
            res = cursor.fetchall()
            df = pd.DataFrame(data=res, columns=['Transaction_ID', 'Share_Price', 'Amount', 'Total_Price', 'Transaction_Type', 'Transaction_Date'])
    return df.to_json(index=False)


@app.get("/getPortfolioTransactions/{portfolioID}")
async def get_portfolio_transactions(portfolioID: int, userId: int, sessionToken: str):
    if not validate_portfolio(portfolioID, sessionToken):
        return JSONResponse(status_code=400, content={"error": "Wrong Token"})

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(load_stock_sql("get_userstock_transactions"), 
                           {"portfolioID": portfolioID, "userID": userId})

            rows = cursor.fetchall()

    df = pd.DataFrame(data=rows, columns=["Transaction_ID", "Stock_ID", "Ticker", "Share_Price", "Amount", "Total_Price", "Transaction_Type", "Transaction_Date"])

    grouped_json = (
        df
        .groupby("Ticker")
        .apply(lambda sub: sub.to_dict(orient="records"))
        .to_json()
    )

    return grouped_json