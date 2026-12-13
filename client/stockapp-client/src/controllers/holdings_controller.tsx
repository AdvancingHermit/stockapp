import { send_get_request, send_post_request, Params } from './api_controller'
import { PortfolioViewModel } from '../models/portfolio_model'
import { HoldingView } from '../models/holding_view_model'
import { CreateHoldingModel,  } from '../models/holding_model'
import { UserLoggedInModel } from '../models/user_model'
import { ViewPortfolioTransactionsModel, ViewPortfolioTransactionsModels } from '../models/transaction_model'

export async function create_holding(holding: CreateHoldingModel, user: UserLoggedInModel | null)  {
    if (holding == null || user == null)
        return

    const jsonBody: string = JSON.stringify(holding)
    const params: Params = new Params()
    params.set("session_token", user.session_token)

    const result = await send_post_request("createHolding/", jsonBody, params)
    console.log(result)
}

export async function get_holdings_from_portfolio(user: UserLoggedInModel, portfolio: PortfolioViewModel) : Promise<HoldingView[] | null> {
    if (user.session_token == "" || portfolio.portfolio_id == null)
        return null

    const params: Params = new Params()
    params.set("portfolio_id", portfolio.portfolio_id)
    params.set("session_token", user.session_token)

    const holdingsModel = await send_get_request<ViewPortfolioTransactionsModels>("getHoldings/", params)
    const portfolioTransactions = await send_get_request<ViewPortfolioTransactionsModels>("getPortfolioTransactions/", params)

    const tickerPrices: Map<string, number> = await get_stock_prices(holdingsModel)
    const transactions = new Map<string, ViewPortfolioTransactionsModel[]>()
    for (var i = 0; i < portfolioTransactions.holdings.length; i++){
        const transaction: ViewPortfolioTransactionsModel = portfolioTransactions.holdings[i]
        let list = transactions.get(transaction.ticker)
        
        if (list == undefined){
            list = [transaction]
            transactions.set(transaction.ticker, list)
        }
        else {
            list.push(transaction)
        }
    }

    const holdingviews: HoldingView[] = [] 
    for (var i = 0; i < holdingsModel.holdings.length; i++){
        const holding: ViewPortfolioTransactionsModel = holdingsModel.holdings[i]
        
        let shares: number = 0
        let avgPrice: number = 0
        let totalPrice: number = 0
        let currentPrice: number = 0
        
        const stockPrice = tickerPrices.get(holding.ticker)
        if (stockPrice != undefined)
        {
            currentPrice = stockPrice
        }

        const stockTransactions = transactions.get(holding.ticker)
        if (stockTransactions != undefined){
            for (let j = 0; j < stockTransactions.length; j++){
                const transaction = stockTransactions[j]
                shares += transaction.amount
                totalPrice += transaction.total_price
                avgPrice = (avgPrice * shares + transaction.share_price * transaction.amount) / (shares + transaction.amount)
            }
        }

        const holdingview: HoldingView = new HoldingView(holding.holding_id, holding.ticker, shares, avgPrice, totalPrice, currentPrice, portfolio.portfolio_id)
        holdingviews.push(holdingview)
    }
    console.log("return")
    console.log(holdingviews)
    return holdingviews
}   

export async function get_stock_prices(transactions: ViewPortfolioTransactionsModels) : Promise<Map<string, number>> {
    if (transactions == null || transactions.holdings.length == 0)
        return new Map<string, number>()

    const tickers: string[] = []

    for (let i = 0; i < transactions.holdings.length; i++) {
        if (tickers.includes(transactions.holdings[i].ticker)) {
            continue
        }
        console.log(transactions.holdings[i].ticker)
        tickers.push(transactions.holdings[i].ticker)
    }

    const query = tickers.join(",")

    const params: Params = new Params()
    params.set("tickers", query)
    const result = await send_get_request<PriceHistory>("stock/", params)

    type PriceSeries = Record<`${number}`, number | null>
    type PriceHistory = Record<string, PriceSeries>

    const latestTickerPrice = new Map<string, number>()

    for (const [ticker, series] of Object.entries(result)) {
        let latestTs = -Infinity
        let latestPrice: number | null = null

        for (const [ts, price] of Object.entries(series)) {
            const time = Number(ts)
            if (price !== null && time > latestTs) {
                latestTs = time
                latestPrice = price
            }
        }

        if (latestPrice !== null)
            latestTickerPrice.set(ticker, latestPrice)
    }

    console.log("stock prices")
    console.log(result)
    return latestTickerPrice
}