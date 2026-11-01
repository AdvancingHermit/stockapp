import { UserRegisterModel, UserLoggedInModel } from '../models/user_model'
import { send_get_request, send_post_request, Params } from './api_controller'

export async function create_user(user: UserRegisterModel)  {
    if (user.username == "" || user.password == "")
        return

    const jsonBody: string = JSON.stringify(user)
    const result = await send_post_request("createUser/", jsonBody)
    console.log(result)
}

type CheckUserResponse = {
  success?: boolean
  message?: string
  user_id?: string
  session_token?: string
}

export async function check_user(user: UserRegisterModel) : Promise<UserLoggedInModel | null> {
    if (user.username == "" || user.password == "")
        return null

    const params: Params = new Params()
    params.set("username", user.username)
    params.set("password", user.password)

    const result = await send_get_request<CheckUserResponse>("checkUser/", params)

    if (!result.user_id || !result.session_token) {
        console.log(result.message)
        return null
    }

    return new UserLoggedInModel(Number(result.user_id), user.username, result.session_token)
}