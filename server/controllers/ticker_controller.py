from models.api.ticker_price_models import TickersPriceIn, TickerPricesOut
from services.stock.interfaces.ticker_prices import TickerPrices

def get_ticker_prices(ticker_service: TickerPrices, tickers_in: TickersPriceIn) -> TickerPricesOut:
    result = ticker_service.get_ticker_prices(tickers_in)
    return result