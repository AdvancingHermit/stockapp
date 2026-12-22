import { useState } from "react"
import type { SubmitEvent, Dispatch, SetStateAction } from "react"
import Popup from './generics/popup'
import { useUser } from "../controllers/global_controller"
import { create_holding } from "../controllers/holdings_controller"
import { CreateHoldingModel } from "../models/holding_model"


type AddHoldingProps = {
  portfolioId: number
  canShow: [boolean, Dispatch<SetStateAction<boolean>>]
}

export default function AddHoldingComponent({ portfolioId, canShow }: AddHoldingProps) {
  const { user } = useUser()
  const [open, setOpen] = canShow
  const [ticker, setTicker] = useState("")

  async function handleSubmit(e: SubmitEvent<HTMLFormElement>) {
    e.preventDefault()                       // stop the page from reloading
    const value = ticker.trim().toUpperCase()
    if (!value) 
      return
    if (user == null) 
      return

    try {
      await create_holding(new CreateHoldingModel(portfolioId, value), user)
      setTicker("")
    } catch (err) {
    } finally {
    }
  }

  return (
    <Popup showPopup={open} closePopup={() => setOpen(false)} >
      <form onSubmit={handleSubmit}>
        <h3>Add Holding</h3>
        <input
          value={ticker}
          onChange={e => setTicker(e.target.value)}
          placeholder="Ticker, e.g. AAPL"
          autoFocus
        />
        <button type="submit">Add</button>
      </form>
    </Popup>
  )
}
