export class CreateHoldingModel {
    portfolioID: number
    ticker: string

  constructor(portfolioID: number, ticker: string) {
    this.portfolioID = portfolioID
    this.ticker = ticker
  }
}