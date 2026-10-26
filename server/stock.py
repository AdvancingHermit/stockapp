from yahooquery import Ticker

def get_tickers(tickers: str):
    formattedString = tickers.replace(",", " ")
    tickers = Ticker(formattedString)
    df = tickers.history(period='7d', interval='1d')
    df = df.drop(['open', 'high', 'low', 'volume', 'adjclose'], axis=1)
    df = df.reset_index()
    df = df.pivot(index='date', columns='symbol', values='close')
    return df.to_json()