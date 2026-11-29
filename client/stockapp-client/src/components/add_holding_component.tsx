import { useEffect, useRef, useState } from "react"
import type { SubmitEvent } from "react"
import { useUser } from "../controllers/global_controller"
import { create_holding } from "../controllers/holdings_controller"
import { CreateHoldingModel } from "../models/holding_model"

type AddHoldingProps = {
  portfolioId: number
  onClose: () => void
  onAdded?: () => void   // optional: lets the parent refresh after a successful add
}

export default function AddHoldingComponent({ portfolioId, onClose, onAdded }: AddHoldingProps) {
  const { user } = useUser()
  const dialogRef = useRef<HTMLDialogElement>(null)
  const [ticker, setTicker] = useState("")
  const [submitting, setSubmitting] = useState(false)
  const [error, setError] = useState<string | null>(null)

  // Open as a modal when mounted; close it again when unmounted
  useEffect(() => {
    const dialog = dialogRef.current
    if (dialog && !dialog.open) dialog.showModal()
    return () => dialog?.close()
  }, [])

  async function handleSubmit(e: SubmitEvent<HTMLFormElement>) {
    e.preventDefault()                       // stop the page from reloading
    const value = ticker.trim().toUpperCase()
    if (!value) return setError("Enter a ticker")
    if (user == null) return setError("You must be logged in")

    setSubmitting(true)
    setError(null)
    try {
      await create_holding(new CreateHoldingModel(portfolioId, value), user)
      setTicker("")
      onAdded?.()
      onClose()
    } catch (err) {
      setError(err instanceof Error ? err.message : "Could not add holding")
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
        <h3>Add Holding</h3>
        <input
          value={ticker}
          onChange={e => setTicker(e.target.value)}
          placeholder="Ticker, e.g. AAPL"
          autoFocus
          disabled={submitting}
        />
        <button type="submit" disabled={submitting}>
          {submitting ? "Adding…" : "Add"}
        </button>
        <button type="button" onClick={onClose} disabled={submitting}>Cancel</button>
        {error && <p role="alert">{error}</p>}
      </form>
    </dialog>
  )
}
