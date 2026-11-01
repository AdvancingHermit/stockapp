export class CreatePortfolioModel {
    portfolioName: string
    userID: number

  constructor(name: string, userID: number) {
    this.portfolioName = name
    this.userID = userID
  }
}

export class PortfolioViewModel {
    id: number
    name: string

  constructor(id: number, name: string) {
    this.id = id
    this.name = name
  }
}