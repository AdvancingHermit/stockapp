export class CreatePortfolioModel {
    portfolio_name: string
    user_id: number

  constructor(portfolio_name: string, user_id: number) {
    this.portfolio_name = portfolio_name
    this.user_id = user_id
  }
}

export class PortfolioViewModels {
    portfolios: PortfolioViewModel[]

  constructor(portfolios: PortfolioViewModel[]) {
    this.portfolios = portfolios
  }
}

export class PortfolioViewModel {
    portfolio_id: number
    portfolio_name: string

  constructor(portfolio_id: number, portfolio_name: string) {
    this.portfolio_id = portfolio_id
    this.portfolio_name = portfolio_name
  }
}