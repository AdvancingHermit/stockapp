export class HoldingView {
    holdingID: number
    ticker: string
    shares: number
    avgPrice: number
    totalPrice: number
    portfolioID: number
    stockID: number

  constructor(holdingID: number, ticker: string, shares: number, avgPrice: number, totalPrice: number, portfolioID: number, stockID: number) {
    this.holdingID = holdingID
    this.ticker = ticker
    this.shares = shares
    this.avgPrice = avgPrice
    this.totalPrice = totalPrice
    this.portfolioID = portfolioID
    this.stockID = stockID
  }
}