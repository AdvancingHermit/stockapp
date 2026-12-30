export class HoldingView {
    holding_id: number
    ticker: string
    shares: number
    avg_price: number
    total_price: number
    current_price: number
    portfolio_id: number
    one_day_change: number
    one_day_change_perc: number
    total_change: number
    total_change_perc: number

  constructor(holding_id: number, ticker: string, shares: number, avg_price: number, total_price: number, current_price: number, portfolio_id: number, 
              one_day_change: number, one_day_change_perc: number, total_change: number, total_change_perc: number) {
    this.holding_id = holding_id
    this.ticker = ticker
    this.shares = shares
    this.avg_price = avg_price
    this.total_price = total_price
    this.current_price = current_price
    this.portfolio_id = portfolio_id
    this.one_day_change = one_day_change
    this.one_day_change_perc = one_day_change_perc
    this.total_change = total_change
    this.total_change_perc = total_change_perc
  }
}