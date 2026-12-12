import { UserRegisterModel, UserLoggedInModel } from '../models/user_model'
import { send_post_request, Params } from './api_controller'

export async function create_user(user: UserRegisterModel)  {
    if (user.username == "" || user.password == "")
        return

    const jsonBody: string = JSON.stringify(user)
    const result = await send_post_request("createUser/", jsonBody)
    console.log(result)
}

export async function check_user(user: UserRegisterModel) : Promise<UserLoggedInModel | null> {
    if (user.username == "" || user.password == "")
        return null

    const params: Params = new Params()
    const body: string = JSON.stringify(new UserRegisterModel(user.username, user.password))

    const result = await send_post_request<UserLoggedInModel | null>("checkUser/", body, params)
    
    console.log("got2")
    console.log(result)
    if (result != undefined){
        return new UserLoggedInModel(result.user_id, result.username, result.session_token)
    }
    return result
}