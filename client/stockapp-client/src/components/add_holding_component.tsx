import { useState } from "react"
import type { SubmitEvent } from "react"

type AddHoldingProps = {
  onAdd: (ticker: string) => Promise<void>
  onCancel?: () => void
}

export default function AddHoldingComponent({ onAdd, onCancel }: AddHoldingProps) {
  const [ticker, setTicker] = useState("")
  const [submitting, setSubmitting] = useState(false)
  const [error, setError] = useState<string | null>(null)

  async function handleSubmit(e: SubmitEvent<HTMLFormElement>) {
    e.preventDefault()                       // stop the page from reloading
    const value = ticker.trim().toUpperCase()
    if (!value) return setError("Enter a ticker")

    setSubmitting(true)
    setError(null)
    try {
      await onAdd(value)
      setTicker("")
    } catch (err) {
      setError(err instanceof Error ? err.message : "Could not add holding")
    } finally {
      setSubmitting(false)
    }
  }

  return (
    <form onSubmit={handleSubmit}>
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
      {onCancel && <button type="button" onClick={onCancel}>Cancel</button>}
      {error && <p role="alert">{error}</p>}
    </form>
  )
}