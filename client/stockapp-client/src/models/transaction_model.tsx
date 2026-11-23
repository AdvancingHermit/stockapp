export class CreateTransactionModel {
    holdingID: number
    sharePrice: number
    amount: number
    totalPrice: number
    transactionType: number
    transactionDate: number

  constructor(holdingID: number, sharePrice: number, amount: number, totalPrice: number, transactionType: number, transactionDate: string) {
    this.holdingID = holdingID
    this.sharePrice = sharePrice
    this.amount = amount
    this.totalPrice = totalPrice
    this.transactionType = transactionType
    this.transactionDate = Date.parse(transactionDate)
  }
}

export class ViewPortfolioTransactionsModels {
    holdings: ViewPortfolioTransactionsModel[]

  constructor(holdings: ViewPortfolioTransactionsModel[]) {
    this.holdings = holdings
  }
}

export class ViewPortfolioTransactionsModel {
    transactionID: number
    holdingID: number
    ticker: string
    name: string
    sharePrice: number
    amount: number
    totalPrice: number
    transactionType: number
    transactionDate: number

  constructor(transactionID: number, holdingID: number, ticker: string, name: string, sharePrice: number, amount: number, totalPrice: number, transactionType: number, transactionDate: string) {
    this.transactionID = transactionID
    this.holdingID = holdingID
    this.ticker = ticker
    this.name = name
    this.sharePrice = sharePrice
    this.amount = amount
    this.totalPrice = totalPrice
    this.transactionType = transactionType
    this.transactionDate = Date.parse(transactionDate)
  }
}