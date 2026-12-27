from yahooquery import Ticker
import pandas as pd
from pandas import DataFrame
from services.stock.interfaces.ticker_prices import TickerPrices, TickersPriceIn, TickerPriceOut, TickerPricesOut

class YQueryTickerPrices(TickerPrices):
    def _get_prices(self, tickers_in: TickersPriceIn) -> DataFrame:
        formattedString = " ".join(tickers_in.tickers)
        tickers = Ticker(formattedString)
        df = tickers.history(period=tickers_in.period, interval='1d')
        df = df.reset_index()
        df['date'] = pd.to_datetime(df['date'], utc=True)
        df = df.pivot(index='date', columns='symbol', values='close')
        return df

    def _df_to_tickerPriceOut(self, price_df: DataFrame) -> TickerPriceOut:
        sorted_prices = price_df.dropna().sort_index(ascending=False)

        last_price = float(sorted_prices.iloc[0])
        second_last_price = float(sorted_prices.iloc[1])
        one_day_change = last_price - second_last_price
        prices_dict = price_df.dropna().to_dict()

        return TickerPriceOut(current_price=last_price, one_day_change=one_day_change, historic_prices=prices_dict) 

    def get_ticker_prices(self, tickers_in: TickersPriceIn) -> TickerPricesOut:
        prices_df = self._get_prices(tickers_in)

        ticker_prices = TickerPricesOut(prices=dict())
        for ticker in tickers_in.tickers:
            ticker_price = self._df_to_tickerPriceOut(prices_df[ticker])
            ticker_prices.prices[ticker] = ticker_price

        return ticker_prices
        