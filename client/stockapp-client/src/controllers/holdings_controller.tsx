import { send_get_request, send_post_request, Params } from './api_controller'
import { PortfolioViewModel } from '../models/portfolio_model'
import { HoldingView, HoldingViews } from '../models/holding_view_model'
import { CreateHoldingModel,  } from '../models/holding_model'
import { UserLoggedInModel } from '../models/user_model'
import { ViewPortfolioTransactionsModel, ViewPortfolioTransactionsModels } from '../models/transaction_model'

export async function create_holding(holding: CreateHoldingModel, user: UserLoggedInModel | null)  {
    if (holding == null || user == null)
        return

    const jsonBody: string = JSON.stringify(holding)
    const params: Params = new Params()
    params.set("sessionToken", user.token)

    const result = await send_post_request("createHolding/", jsonBody, params)
    console.log(result)
}

export async function get_holdings_from_portfolio(user: UserLoggedInModel, portfolio: PortfolioViewModel) : Promise<HoldingView[] | null> {
    if (user.token == "" || portfolio.id == null)
        return null

    const params: Params = new Params()
    params.set("portfolioID", portfolio.id)
    params.set("sessionToken", user.token)

    const holdingsModel = await send_get_request<ViewPortfolioTransactionsModels>("getHoldings/", params)
    console.log("holdings")
    
    const result = await send_get_request<ViewPortfolioTransactionsModels>("getPortfolioTransactions/", params)
    const tickerPrices = await get_stock_prices(holdingsModel)
    console.log("prices")
    console.log(tickerPrices)
    console.log(result)

    const holdingviews = new Map<string, HoldingView>()

    for (var i = 0; i < holdingsModel.holdings.length; i++){
        var view = holdingviews.get(holdingsModel.holdings[i].ticker)
        
        if (view == undefined){
            const tickerPrice: number | undefined = tickerPrices.get(holdingsModel.holdings[i].ticker)
            if (tickerPrice == undefined)
                continue

            view = new HoldingView(holdingsModel.holdings[i].holdingID, holdingsModel.holdings[i].ticker, holdingsModel.holdings[i].amount, holdingsModel.holdings[i].sharePrice, holdingsModel.holdings[i].totalPrice, tickerPrice, portfolio.id)
            holdingviews.set(holdingsModel.holdings[i].ticker, view)
        }
        else {
            view.shares += holdingsModel.holdings[i].amount
            view.totalPrice += holdingsModel.holdings[i].totalPrice
            view.avgPrice = (view.avgPrice * view.shares + holdingsModel.holdings[i].sharePrice * holdingsModel.holdings[i].amount) / (view.shares + holdingsModel.holdings[i].amount)
        }
    }

    return Array.from(holdingviews.values())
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

    console.log(result)
    return latestTickerPrice
}