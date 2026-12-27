from typing import Protocol
from models.api.ticker_price_models import TickersPriceIn, TickerPriceOut, TickerPricesOut

class TickerPrices(Protocol):
    def get_ticker_prices(self, tickers_in: TickersPriceIn) -> TickerPricesOut:
        raise NotImplementedError