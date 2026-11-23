export class CreateHoldingModel {
    portfolioID: number
    ticker: string

  constructor(portfolioID: number, ticker: string) {
    this.portfolioID = portfolioID
    this.ticker = ticker
  }
}

export class DBHoldingModel {
    holdingId: number
    ticker: string

  constructor(portfolioID: number, ticker: string) {
    this.portfolioID = portfolioID
    this.ticker = ticker
  }
}