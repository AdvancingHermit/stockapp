import { useEffect, useRef, useState } from "react"
import type { SubmitEvent } from "react"
import { useUser } from "../controllers/global_controller"
import { create_transaction } from "../controllers/transactions_controller"
import { CreateTransactionModel, TransactionType } from "../models/transaction_model"

const BUY = TransactionType.Buy
const SELL = TransactionType.Sell

type AddTransactionProps = {
  holdingId: number | null
  onClose: () => void
  onAdded?: () => void   // optional: lets the parent refresh after a successful add
}

function today(): string {
  return new Date().toISOString().slice(0, 10)   // yyyy-mm-dd for <input type="date">
}

export default function AddTransactionComponent({ holdingId, onClose, onAdded }: AddTransactionProps) {
  const { user } = useUser()
  const dialogRef = useRef<HTMLDialogElement>(null)
  const [transactionType, setTransactionType] = useState<number>(BUY)
  const [amount, setAmount] = useState("")
  const [sharePrice, setSharePrice] = useState("")
  const [date, setDate] = useState(today())
  const [submitting, setSubmitting] = useState(false)
  const [error, setError] = useState<string | null>(null)

  // Open as a modal when mounted; close it again when unmounted
  useEffect(() => {
    const dialog = dialogRef.current
    if (dialog && !dialog.open) dialog.showModal()
    return () => dialog?.close()
  }, [])

  const amountNum = Number(amount)
  const priceNum = Number(sharePrice)
  const total = amountNum > 0 && priceNum > 0 ? amountNum * priceNum : 0

  async function handleSubmit(e: SubmitEvent<HTMLFormElement>) {
    e.preventDefault()                       // stop the page from reloading
    if (holdingId == null) return setError("No holding")
    if (!(amountNum > 0)) return setError("Enter a number of shares above 0")
    if (!(priceNum > 0)) return setError("Enter a share price above 0")
    if (!date) return setError("Pick a date")
    if (user == null) return setError("You must be logged in")

    setSubmitting(true)
    setError(null)
    try {
      const transaction = new CreateTransactionModel(holdingId, priceNum, amountNum, total, transactionType, date)
      await create_transaction(transaction, user)
      onAdded?.()
      onClose()
    } catch (err) {
      setError(err instanceof Error ? err.message : "Could not add transaction")
    } finally {
      setSubmitting(false)
    }
  }

  return (
    <dialog
      ref={dialogRef}
      onCancel={e => { e.preventDefault(); if (!submitting) onClose() }}   // Esc key
      onClick={e => { if (e.target === dialogRef.current && !submitting) onClose() }}  // backdrop click
    >
      <form onSubmit={handleSubmit}>
        <h3>Add Transaction</h3>

        <label>
          Type
          <select
            value={transactionType}
            onChange={e => setTransactionType(Number(e.target.value))}
            disabled={submitting}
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
            step="any"
            value={amount}
            onChange={e => setAmount(e.target.value)}
            autoFocus
            disabled={submitting}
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
            disabled={submitting}
          />
        </label>

        <label>
          Date
          <input
            type="date"
            value={date}
            onChange={e => setDate(e.target.value)}
            disabled={submitting}
          />
        </label>

        <p>Total: {total.toFixed(2)}</p>

        <button type="submit" disabled={submitting}>
          {submitting ? "Adding…" : "Add"}
        </button>
        <button type="button" onClick={onClose} disabled={submitting}>Cancel</button>
        {error && <p role="alert">{error}</p>}
      </form>
    </dialog>
  )
}
