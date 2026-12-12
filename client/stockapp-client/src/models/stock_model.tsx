export class Stock {
    id: number
    ticker: string
    name?: string

  constructor(stock_id: number, ticker: string, name?: string) {
    this.id = stock_id
    this.ticker = ticker
    this.name = name
  }
}