export class CreateTransactionModel {
    private holdingID: number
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

export class ViewTransactionModel {
    private transactionID: number
    private holdingID: number
    sharePrice: number
    amount: number
    totalPrice: number
    transactionType: number
    transactionDate: number

  constructor(transactionID: number, holdingID: number, sharePrice: number, amount: number, totalPrice: number, transactionType: number, transactionDate: string) {
    this.transactionID = transactionID
    this.holdingID = holdingID
    this.sharePrice = sharePrice
    this.amount = amount
    this.totalPrice = totalPrice
    this.transactionType = transactionType
    this.transactionDate = Date.parse(transactionDate)
  }
}