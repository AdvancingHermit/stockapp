export class HoldingViews {
    holdings: HoldingView[]

  constructor(holdings: HoldingView[]) {
    this.holdings = holdings
  }
}

export class HoldingView {
    holdingID: number
    ticker: string
    shares: number
    avgPrice: number
    totalPrice: number
    currentPrice: number
    portfolioID: number

  constructor(holdingID: number, ticker: string, shares: number, avgPrice: number, totalPrice: number, currentPrice: number, portfolioID: number) {
    this.holdingID = holdingID
    this.ticker = ticker
    this.shares = shares
    this.avgPrice = avgPrice
    this.totalPrice = totalPrice
    this.currentPrice = currentPrice
    this.portfolioID = portfolioID
  }
}