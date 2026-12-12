import { send_get_request, send_post_request, Params } from './api_controller'
import { CreatePortfolioModel, PortfolioViewModel } from '../models/portfolio_model'
import { UserLoggedInModel } from '../models/user_model'

export async function create_portfolio(portfolio: CreatePortfolioModel, user: UserLoggedInModel | null)  {
    if (portfolio.portfolio_name == "" || user == null || user.session_token == null)
        return

    const jsonBody: string = JSON.stringify(portfolio)
    const params: Params = new Params()
    params.set("session_token", user.session_token)

    const result = await send_post_request("createPortfolio/", jsonBody, params)
    console.log(result)
}

export async function get_portfolios_for_user(user: UserLoggedInModel | null) : Promise<PortfolioViewModel[] | null> {
    if (user == null || user.username == "" || user.session_token == "")
        return null

    console.log("got user")
    console.log(user)
    console.log(user.id)

    const params: Params = new Params()
    params.set("user_id", user.id)
    params.set("session_token", user.session_token)

    const result = await send_get_request<PortfolioViewModel[]>("getPortfolios/", params)
    return result
}