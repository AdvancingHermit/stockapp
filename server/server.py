from fastapi import FastAPI, Query
from models import *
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
async def create_item(user: User):
    try:
        with get_connection() as connection:
            with connection.cursor() as cursor:
                hashed_password = bcrypt.hashpw(user.password.encode('utf-8'), bcrypt.gensalt())
                hashed_password_str = hashed_password.decode('utf-8') 
                user_id_var = cursor.var(oracledb.NUMBER)

                cursor.execute("""
                    INSERT INTO USERS (USERNAME, PASSWORD) 
                    VALUES (:usernameIn, :passwordIn)
                    RETURNING USER_ID INTO :user_id_out
                """, {
                    "usernameIn": user.username,
                    "passwordIn": hashed_password_str,
                    "user_id_out": user_id_var
                })

                user_id = user_id_var.getvalue()[0]

                session_id = str(uuid.uuid4())
                session_token = str(uuid.uuid4())

                cursor.execute("""
                    INSERT INTO USERSESSION (SESSION_ID, SESSION_TOKEN, USER_ID)
                    VALUES (:session_id, :session_token, :user_id)
                """, {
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
async def create_item(portfolio: Portfolio, sessionToken: str):
    if not validate_token(portfolio.userID, sessionToken):
        return JSONResponse(status_code=400, content={"error": "Wrong Token"})
    with get_connection() as connection:
        with connection.cursor() as cursor:
            print(portfolio)
            cursor.execute("""INSERT INTO PORTFOLIOS (USER_ID, PORTFOLIO_NAME) VALUES (:userID, :portfolioName)""", 
                        {"userID": portfolio.userID, "portfolioName": portfolio.portfolioName})
            connection.commit()
    return portfolio
    
@app.post("/createStock/")
async def create_item(stock: Stock, sessionToken: str):
    if not validate_portfolio(stock.portfolioID, sessionToken):
        return JSONResponse(status_code=400, content={"error": "Wrong Token"})
    print("YO")
    print(stock)
    with get_connection() as connection:
        with connection.cursor() as cursor:
            print(stock)
            cursor.execute("""INSERT INTO STOCKS (PORTFOLIO_ID, TICKER) VALUES (:portfolioID, :ticker )""", 
                        {"portfolioID": stock.portfolioID, "TICKER": stock.ticker})
            connection.commit()
    return stock

@app.post("/createTransaction/")
async def create_item(transaction: Transaction, sessionToken: str):
    if not validate_stock(transaction.stockID, sessionToken):
        return JSONResponse(status_code=400, content={"error": "Wrong Token"})
    print(transaction)
    with get_connection() as connection:
        with connection.cursor() as cursor:
            print(transaction)
            cursor.execute("""INSERT INTO TRANSACTIONS (STOCK_ID, SHARE_PRICE, AMOUNT, TOTAL_PRICE, TRANSACTION_TYPE, TRANSACTION_DATE) 
                        VALUES (:stockID, :sharePrice, :amount, :totalPrice, :transactionType, :transactionDate )""", 
                        {"stockID": transaction.stockID, "sharePrice": transaction.sharePrice, "amount": transaction.amount, "totalPrice": transaction.totalPrice, "transactionType": transaction.transactionType, "transactionDate": transaction.transactionDate})
            connection.commit()
    return transaction

@app.get("/checkUser/")
async def read_item(username: str, password: str):
    with get_connection() as connection:
        with connection.cursor() as cursor:
            print(username, password)
            cursor.execute("""SELECT USER_ID, PASSWORD FROM USERS WHERE USERNAME = :usernameIn """, 
                        {"usernameIn": username})
            row = cursor.fetchone()

            if not row: 
                return {"success": False, "message": "User not found"}

            user_id, hashed_password = row

            if not bcrypt.checkpw(password.encode('utf-8'), hashed_password.encode('utf-8')):
                return {"success": False, "message": "Incorrect password"}
            
            new_session_token = str(uuid.uuid4())

            cursor.execute("""
                UPDATE USERSESSION 
                SET SESSION_TOKEN = :new_token
                WHERE USER_ID = :user_id
            """, {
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
            cursor.execute("""SELECT PORTFOLIO_ID, PORTFOLIO_NAME FROM PORTFOLIOS WHERE USER_ID = :userID """, 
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
            cursor.execute("""SELECT STOCK_ID, TICKER FROM STOCKS WHERE PORTFOLIO_ID = :PortfolioID """, 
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
            cursor.execute("""SELECT TRANSACTION_ID, SHARE_PRICE, AMOUNT, TOTAL_PRICE, TRANSACTION_TYPE, TRANSACTION_DATE 
                        FROM TRANSACTIONS 
                        WHERE STOCK_ID = :stockID """, 
                        {"stockID": stockID})
            res = cursor.fetchall()
            df = pd.DataFrame(data=res, columns=['Transaction_ID', 'Share_Price', 'Amount', 'Total_Price', 'Transaction_Type', 'Transaction_Date'])
    return df.to_json(index=False)


@app.get("/getPortfolioTransactions/{portfolioID}")
async def get_portfolio_transactions(portfolioID: int, sessionToken: str):
    if not validate_portfolio(portfolioID, sessionToken):
        return JSONResponse(status_code=400, content={"error": "Wrong Token"})

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT
                    t.TRANSACTION_ID,
                    t.STOCK_ID,
                    s.TICKER,
                    t.SHARE_PRICE,
                    t.AMOUNT,
                    t.TOTAL_PRICE,
                    t.TRANSACTION_TYPE,
                    t.TRANSACTION_DATE
                FROM TRANSACTIONS t
                JOIN STOCKS s
                  ON t.STOCK_ID = s.STOCK_ID
                WHERE s.PORTFOLIO_ID = :portfolioID
                ORDER BY t.TRANSACTION_DATE
            """, {"portfolioID": portfolioID})

            rows = cursor.fetchall()

    df = pd.DataFrame(data=rows, columns=["Transaction_ID", "Stock_ID", "Ticker", "Share_Price", "Amount", "Total_Price", "Transaction_Type", "Transaction_Date"])

    grouped_json = (
        df
        .groupby("Ticker")
        .apply(lambda sub: sub.to_dict(orient="records"))
        .to_json()
    )

    return grouped_json