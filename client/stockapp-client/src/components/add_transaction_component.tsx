import { useState } from "react"
import type { Dispatch, SetStateAction } from "react"
import type { SubmitEvent } from "react"
import Popup from './generics/popup'
import { useUser } from "../controllers/global_controller"
import { create_transaction } from "../controllers/transactions_controller"
import { CreateTransactionModel, TransactionType } from "../models/transaction_model"

const BUY = TransactionType.Buy
const SELL = TransactionType.Sell

type AddTransactionProps = {
  holdingId: number | null
  canShow: [boolean, Dispatch<SetStateAction<boolean>>]
}

function today(): string {
  return new Date().toISOString().slice(0, 10)   // yyyy-mm-dd for <input type="date">
}

export default function AddTransactionComponent({ holdingId, canShow }: AddTransactionProps) {
  const { user } = useUser()
  const [transactionType, setTransactionType] = useState<number>(BUY)
  const [amount, setAmount] = useState("")
  const [sharePrice, setSharePrice] = useState("")
  const [totalAmount, setTotalAmount] = useState("")
  const [date, setDate] = useState(today())
  const [show, setShow] = canShow

  const amountNum = Number(amount)
  const priceNum = Number(sharePrice)
  const totalAmountNum = Number(totalAmount)

  async function handleSubmit(e: SubmitEvent<HTMLFormElement>) {
    e.preventDefault()                       // stop the page from reloading
    if (holdingId == null) 
      return
    if (!(amountNum > 0)) 
      return
    if (!(priceNum > 0))
      return
    if (!(totalAmountNum > 0))
      return
    if (!date) 
      return
    if (user == null) 
      return
    try {
      const transaction = new CreateTransactionModel(holdingId, priceNum, amountNum, totalAmountNum, transactionType, date)
      console.log("Creating Transaction")
      console.log(transaction)
      await create_transaction(transaction, user)
    } catch (err) {
    } finally {
    }
  }

  return (
    <Popup showPopup={show} closePopup={() => setShow(false)} >
      <form onSubmit={handleSubmit}>
        <h3>Add Transaction</h3>

        <label>
          Type
          <select
            value={transactionType}
            onChange={e => setTransactionType(Number(e.target.value))}
          >
            <option value={BUY}>Buy</option>
            <option value={SELL}>Sell</option>
          </select>
        </label>

        <label>
          Shares
          <input
            type="number"
            min="0"
            step="1"
            value={amount}
            onChange={e => setAmount(e.target.value)}
            autoFocus
          />
        </label>

        <label>
          Share price
          <input
            type="number"
            min="0"
            step="any"
            value={sharePrice}
            onChange={e => setSharePrice(e.target.value)}
          />
        </label>

        <label>
          Total Amount:
          <input
            type="number"
            min="0"
            step="any"
            value={totalAmount}
            onChange={e => setTotalAmount(e.target.value)}
          />
        </label>

        <label>
          Date
          <input
            type="date"
            value={date}
            onChange={e => setDate(e.target.value)}
          />
        </label>
        <button type="submit">Add</button>
      </form>
    </Popup>
  )
}
