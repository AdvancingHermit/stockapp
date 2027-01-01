import { send_get_request, send_post_request, Params } from './api_controller'
import { PortfolioViewModel } from '../models/portfolio_model'
import { HoldingView } from '../models/holding_view_model'
import { CreateHoldingModel } from '../models/holding_model'
import { TickerPriceModelAPIIn, TickerPricesModelAPIOut } from '../models/ticker_price_models'
import { UserLoggedInModel } from '../models/user_model'
import { TransactionType, ViewPortfolioTransactionsModel, ViewPortfolioTransactionsModels } from '../models/transaction_model'
import { HoldingModelAPIOut, HoldingsModelAPIOut } from '../models/holding_model'

export async function create_holding(holding: CreateHoldingModel, user: UserLoggedInModel | null)  {
    if (holding == null || user == null)
        return

    const jsonBody: string = JSON.stringify(holding)

    const result = await send_post_request("createHolding/", jsonBody, user.session_token)
    console.log(result)
}

export async function get_holdings_from_portfolio(user: UserLoggedInModel, portfolio: PortfolioViewModel) : Promise<HoldingView[] | null> {
    if (user.session_token == "" || portfolio.portfolio_id == null)
        return null

    const params: Params = new Params()
    params.set("portfolio_id", portfolio.portfolio_id)

    const holdingsModel = await send_get_request<HoldingsModelAPIOut>("getHoldings/", user.session_token, params)
    const portfolioTransactions = await send_get_request<ViewPortfolioTransactionsModels>("getPortfolioTransactions/", user.session_token, params)

    const tickerPrices: TickerPricesModelAPIOut = await get_stock_prices(holdingsModel)
    const transactions = new Map<string, ViewPortfolioTransactionsModel[]>()
    for (var i = 0; i < portfolioTransactions.transactions.length; i++){
        const transaction: ViewPortfolioTransactionsModel = portfolioTransactions.transactions[i]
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
        const holding: HoldingModelAPIOut = holdingsModel.holdings[i]
        
        let shares: number = 0
        let avgPrice: number = 0
        let totalPrice: number = 0
        let currentPrice: number = 0
        let oneDayChange: number = 0
        let oneDayChangePerc: number = 0
        let totalChange: number = 0
        let totalChangePerc: number = 0
        
        const stockPrice = tickerPrices.prices[holding.ticker]
        if (stockPrice != undefined)
        {
            currentPrice = stockPrice.current_price
            oneDayChange = stockPrice.one_day_change
            oneDayChangePerc = (currentPrice / (currentPrice - oneDayChange)) - 1 // new / old - 1
        }

        const stockTransactions = transactions.get(holding.ticker)
        if (stockTransactions != undefined){
            for (let j = 0; j < stockTransactions.length; j++){
                const transaction = stockTransactions[j]

                if (transaction.transaction_type == TransactionType.Buy){
                    totalPrice += transaction.total_price
                    shares += transaction.amount
                }
                else if (transaction.transaction_type == TransactionType.Sell){
                    totalPrice -= transaction.total_price
                    shares -= transaction.amount
                }
            }
            const curMarketValue = shares * currentPrice 
            totalChange = curMarketValue - totalPrice
            totalChangePerc = (curMarketValue / totalPrice) - 1
            if (shares != 0){
                avgPrice = totalPrice / shares   
            }
        }

        const holdingview: HoldingView = new HoldingView(holding.holding_id, holding.ticker, shares, avgPrice, totalPrice, currentPrice, portfolio.portfolio_id,
                                                         oneDayChange, oneDayChangePerc, totalChange, totalChangePerc)
        holdingviews.push(holdingview)
    }
    console.log("return")
    console.log(holdingviews)
    return holdingviews
}   

export async function get_stock_prices(holdings: HoldingsModelAPIOut) : Promise<TickerPricesModelAPIOut> {
    if (holdings == null || holdings.holdings.length == 0)
        return new TickerPricesModelAPIOut({});

    const tickers: string[] = []

    for (let i = 0; i < holdings.holdings.length; i++) {
        if (tickers.includes(holdings.holdings[i].ticker)) {
            continue
        }
        console.log(holdings.holdings[i].ticker)
        tickers.push(holdings.holdings[i].ticker)
    }

    const params: Params = new Params()
    const ticker_price_body: string = JSON.stringify(new TickerPriceModelAPIIn(tickers))

    const result = await send_post_request<TickerPricesModelAPIOut>("stock/", ticker_price_body, undefined, params)
    console.log("stock prices")
    console.log(result)
    return result
}