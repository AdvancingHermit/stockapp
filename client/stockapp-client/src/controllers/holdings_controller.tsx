import { send_get_request, send_post_request, Params } from './api_controller'
import { CreatePortfolioModel, PortfolioViewModel } from '../models/portfolio_model'
import { UserLoggedInModel } from '../models/user_model'

export async function create_portfolio(portfolio: CreatePortfolioModel)  {
    if (portfolio.portfolioName == "")
        return

    const jsonBody: string = JSON.stringify(portfolio)
    const result = await send_post_request("createPortfolio/", jsonBody)
    console.log(result)
}

export async function get_portfolios_for_user(user: UserLoggedInModel, portfolio: PortfolioViewModel) : Promise<PortfolioViewModel | null> {
    if (user.token == "" || portfolio.id == null)
        return null

    const params: Params = new Params()
    params.set("portfolioID", portfolio.id)
    params.set("userId", user.id)
    params.set("sessionToken", user.token)

    const result = await send_get_request<PortfolioViewModel>("getPortfolioTransactions/", params)
    return result
}