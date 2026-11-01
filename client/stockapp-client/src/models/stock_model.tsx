export class Stock {
    stockID: number
    ticker: string
    name?: string

  constructor(stockID: number, ticker: string, name?: string) {
    this.stockID = stockID
    this.ticker = ticker
    this.name = name
  }
}