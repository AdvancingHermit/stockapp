export class CreateHoldingModel {
    portfolio_id: number
    ticker: string

  constructor(portfolio_id: number, ticker: string) {
    this.portfolio_id = portfolio_id
    this.ticker = ticker
  }
}