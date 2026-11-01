export class Holding {
    holdingID: number
    portfolioID: number
    stockID: number

  constructor(holdingID: number, portfolioID: number, stockID: number) {
    this.holdingID = holdingID
    this.portfolioID = portfolioID
    this.stockID = stockID
  }
}