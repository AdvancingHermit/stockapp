import { UserRegisterModel, UserLoggedInModel } from '../models/user_model'
import { send_get_request, send_post_request, Params } from './api_controller'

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
    params.set("username", user.username)
    params.set("password", user.password)

    const result = await send_get_request<UserLoggedInModel>("checkUser/", params)
    console.log(result)
    if (result != undefined){
        return new UserLoggedInModel(result.userId, result.username, result.sessionToken)
    }
    return result
}