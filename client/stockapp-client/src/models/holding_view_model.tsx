export class HoldingView {
    holding_id: number
    ticker: string
    shares: number
    avg_price: number
    total_price: number
    current_price: number
    portfolio_id: number

  constructor(holding_id: number, ticker: string, shares: number, avg_price: number, total_price: number, current_price: number, portfolio_id: number) {
    this.holding_id = holding_id
    this.ticker = ticker
    this.shares = shares
    this.avg_price = avg_price
    this.total_price = total_price
    this.current_price = current_price
    this.portfolio_id = portfolio_id
  }
}