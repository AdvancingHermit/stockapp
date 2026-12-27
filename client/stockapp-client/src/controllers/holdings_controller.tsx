import { send_get_request, send_post_request, Params } from './api_controller'
import { PortfolioViewModel } from '../models/portfolio_model'
import { HoldingView } from '../models/holding_view_model'
import { CreateHoldingModel } from '../models/holding_model'
import { TickerPriceModelAPIIn, TickerPriceModelAPIOut, TickerPricesModelAPIOut } from '../models/ticker_price_models'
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

    const tickerPrices: TickerPricesModelAPIOut = await get_stock_prices(holdingsModel)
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
        
        const stockPrice = tickerPrices.prices[holding.ticker]
        if (stockPrice != undefined)
        {
            currentPrice = stockPrice.current_price
        }

        const stockTransactions = transactions.get(holding.ticker)
        if (stockTransactions != undefined){
            for (let j = 0; j < stockTransactions.length; j++){
                const transaction = stockTransactions[j]
                
                totalPrice += transaction.total_price
                avgPrice = (avgPrice * shares + transaction.share_price * transaction.amount) / (shares + transaction.amount)
                shares += transaction.amount
            }
        }

        const holdingview: HoldingView = new HoldingView(holding.holding_id, holding.ticker, shares, avgPrice, totalPrice, currentPrice, portfolio.portfolio_id)
        holdingviews.push(holdingview)
    }
    console.log("return")
    console.log(holdingviews)
    return holdingviews
}   

export async function get_stock_prices(transactions: ViewPortfolioTransactionsModels) : Promise<TickerPricesModelAPIOut> {
    if (transactions == null || transactions.holdings.length == 0)
        return new TickerPricesModelAPIOut({});

    const tickers: string[] = []

    for (let i = 0; i < transactions.holdings.length; i++) {
        if (tickers.includes(transactions.holdings[i].ticker)) {
            continue
        }
        console.log(transactions.holdings[i].ticker)
        tickers.push(transactions.holdings[i].ticker)
    }

    const params: Params = new Params()
    const ticker_price_body: string = JSON.stringify(new TickerPriceModelAPIIn(tickers))

    const result = await send_post_request<TickerPricesModelAPIOut>("stock/", ticker_price_body, params)
    console.log("stock prices")
    console.log(result)
    return result
}