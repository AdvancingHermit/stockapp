import { UserRegisterModel, UserLoggedInModel } from '../models/user_model'
import { send_get_request, send_post_request, Params } from './api_controller'

export async function create_user(user: UserRegisterModel)  {
    if (user.userName == "" || user.password == "")
        return

    const jsonBody: string = JSON.stringify(user)
    const result = await send_post_request("createUser/", jsonBody)
    console.log(result)
}

export async function check_user(user: UserRegisterModel) : Promise<UserLoggedInModel | null> {
    if (user.userName == "" || user.password == "")
        return null

    const params: Params = new Params()
    params.set("username", user.userName)
    params.set("password", user.password)

    const result = await send_get_request<UserLoggedInModel>("createUser/", params)
    console.log(result)
    return result
}