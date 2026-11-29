export const TransactionType = {
    Buy: 1,
    Sell: 2,
} as const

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
    transactionId: number
    holdingId: number
    ticker: string
    name: string
    sharePrice: number
    amount: number
    totalPrice: number
    transactionType: number
    transactionDate: number

  constructor(transactionId: number, holdingId: number, ticker: string, name: string, sharePrice: number, amount: number, totalPrice: number, transactionType: number, transactionDate: string) {
    this.transactionId = transactionId
    this.holdingId = holdingId
    this.ticker = ticker
    this.name = name
    this.sharePrice = sharePrice
    this.amount = amount
    this.totalPrice = totalPrice
    this.transactionType = transactionType
    this.transactionDate = Date.parse(transactionDate)
  }
}