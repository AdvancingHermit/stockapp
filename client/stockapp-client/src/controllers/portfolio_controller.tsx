import { send_get_request, send_post_request, Params } from './api_controller'
import { CreatePortfolioModel, PortfolioViewModel } from '../models/portfolio_model'
import { UserLoggedInModel } from '../models/user_model'

export async function create_portfolio(portfolio: CreatePortfolioModel, user: UserLoggedInModel | null)  {
    if (portfolio.portfolioName == "" || user == null || user.sessionToken == null)
        return

    const jsonBody: string = JSON.stringify(portfolio)
    const params: Params = new Params()
    params.set("sessionToken", user.sessionToken)

    const result = await send_post_request("createPortfolio/", jsonBody, params)
    console.log(result)
}

export async function get_portfolios_for_user(user: UserLoggedInModel | null) : Promise<PortfolioViewModel[] | null> {
    if (user == null || user.username == "" || user.sessionToken == "")
        return null

    console.log("got user")
    console.log(user)
    console.log(user.id)

    const params: Params = new Params()
    params.set("userID", user.id)
    params.set("sessionToken", user.sessionToken)

    const result = await send_get_request<PortfolioViewModel[]>("getPortfolios/", params)
    return result
}