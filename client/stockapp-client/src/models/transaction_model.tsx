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
    transaction_id: number
    holding_id: number
    ticker: string
    name: string
    sharePrice: number
    amount: number
    totalPrice: number
    transactionType: number
    transactionDate: number

  constructor(transaction_id: number, holding_id: number, ticker: string, name: string, sharePrice: number, amount: number, totalPrice: number, transactionType: number, transactionDate: string) {
    this.transaction_id = transaction_id
    this.holding_id = holding_id
    this.ticker = ticker
    this.name = name
    this.sharePrice = sharePrice
    this.amount = amount
    this.totalPrice = totalPrice
    this.transactionType = transactionType
    this.transactionDate = Date.parse(transactionDate)
  }
}