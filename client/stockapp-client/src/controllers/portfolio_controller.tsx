import { send_get_request, send_post_request, Params } from './api_controller'
import { CreatePortfolioModel, PortfolioViewModels, PortfolioViewModel } from '../models/portfolio_model'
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

export async function get_portfolios_for_user(user: UserLoggedInModel | null) : Promise<PortfolioViewModels | null> {
    if (user == null || user.username == "" || user.session_token == "")
        return null

    const params: Params = new Params()
    params.set("user_id", user.id)
    params.set("session_token", user.session_token)

    const result = await send_get_request<PortfolioViewModels>("getPortfolios/", params)
    console.log("yo port")
    console.log(result)
    console.log(result.portfolios.length)
    const viewModels: PortfolioViewModels = new PortfolioViewModels([])
    for (let i = 0; i < result.portfolios.length; i++){
        viewModels.portfolios.push(new PortfolioViewModel(result.portfolios[i].portfolio_id, result.portfolios[i].portfolio_name))
    }
    return viewModels
}