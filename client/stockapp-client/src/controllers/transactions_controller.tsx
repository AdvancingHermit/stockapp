import { send_post_request, Params } from './api_controller'
import { CreateTransactionModel } from '../models/transaction_model'
import { UserLoggedInModel } from '../models/user_model'

export async function create_transaction(transaction: CreateTransactionModel, user: UserLoggedInModel | null) {
    if (transaction == null || user == null)
        return

    const jsonBody: string = JSON.stringify(transaction)
    const params: Params = new Params()
    params.set("session_token", user.session_token)

    const result = await send_post_request("createTransaction/", jsonBody, params)
    console.log(result)
}
