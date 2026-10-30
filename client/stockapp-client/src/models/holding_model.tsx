export class Holding {
    private holdingID: number
    private portfolioID: number
    private stockID: number

  constructor(holdingID: number, portfolioID: number, stockID: number) {
    this.holdingID = holdingID
    this.portfolioID = portfolioID
    this.stockID = stockID
  }
}