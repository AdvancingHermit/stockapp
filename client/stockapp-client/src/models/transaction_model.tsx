export const TransactionType = {
    Buy: 1,
    Sell: 2,
} as const

export class CreateTransactionModel {
    holding_id: number
    share_price: number
    amount: number
    total_price: number
    transaction_type: number
    transaction_date: number

  constructor(holding_id: number, share_price: number, amount: number, total_price: number, transaction_type: number, transaction_date: string) {
    this.holding_id = holding_id
    this.share_price = share_price
    this.amount = amount
    this.total_price = total_price
    this.transaction_type = transaction_type
    this.transaction_date = Date.parse(transaction_date)
  }
}

export class ViewPortfolioTransactionsModels {
    transactions: ViewPortfolioTransactionsModel[]

  constructor(transactions: ViewPortfolioTransactionsModel[]) {
    this.transactions = transactions
  }
}

export class ViewPortfolioTransactionsModel {
    transaction_id: number
    holding_id: number
    ticker: string
    name: string
    share_price: number
    amount: number
    total_price: number
    transaction_type: number
    transaction_date: number

  constructor(transaction_id: number, holding_id: number, ticker: string, name: string, share_price: number, amount: number, total_price: number, transaction_type: number, transaction_date: string) {
    this.transaction_id = transaction_id
    this.holding_id = holding_id
    this.ticker = ticker
    this.name = name
    this.share_price = share_price
    this.amount = amount
    this.total_price = total_price
    this.transaction_type = transaction_type
    this.transaction_date = Date.parse(transaction_date)
  }
}