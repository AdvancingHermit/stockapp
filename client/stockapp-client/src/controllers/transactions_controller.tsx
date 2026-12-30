import { send_post_request } from './api_controller'
import { CreateTransactionModel } from '../models/transaction_model'
import { UserLoggedInModel } from '../models/user_model'

export async function create_transaction(transaction: CreateTransactionModel, user: UserLoggedInModel | null) {
    if (transaction == null || user == null)
        return

    const jsonBody: string = JSON.stringify(transaction)

    const result = await send_post_request("createTransaction/", jsonBody, user.session_token)
    console.log(result)
}
