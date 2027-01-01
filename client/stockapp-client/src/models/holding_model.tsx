export class CreateHoldingModel {
    portfolio_id: number
    ticker: string

    constructor(portfolio_id: number, ticker: string) {
        this.portfolio_id = portfolio_id
        this.ticker = ticker
    }
}


export class HoldingsModelAPIOut {
    holdings: HoldingModelAPIOut[]

    constructor(holdings: HoldingModelAPIOut[]) {
        this.holdings = holdings
    }
}

export class HoldingModelAPIOut {
    holding_id: number
    stock_id: number
    ticker: string
    name: string

    constructor(holding_id: number, stock_id: number, ticker: string, name: string) {
        this.holding_id = holding_id
        this.stock_id = stock_id
        this.ticker = ticker
        this.name = name
    }
}