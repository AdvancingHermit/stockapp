export class TickerPriceModelAPIIn {
    period: string
    tickers: string[]

  constructor(tickers: string[]) {
    this.period = "7d"
    this.tickers = tickers
  }
}

export class TickerPriceModelAPIOut {
    current_price: number
    one_day_change: number
    historic_prices: Record<string, number>

  constructor(current_price: number, one_day_change: number, historic_prices: Record<string, number>) {
    this.current_price = current_price
    this.one_day_change = one_day_change
    this.historic_prices = historic_prices
  }
}

export class TickerPricesModelAPIOut {
    prices: Record<string, TickerPriceModelAPIOut>

  constructor(prices: Record<string, TickerPriceModelAPIOut>) {
    this.prices = prices
  }
}