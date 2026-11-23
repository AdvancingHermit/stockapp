import { useEffect, useState } from "react"
import { HoldingView } from '../models/holding_view_model'
import { useUser } from '../controllers/global_controller'
import { PortfolioViewModel } from '../models/portfolio_model'
import { get_holdings_from_portfolio, create_holding } from '../controllers/holdings_controller'
import HoldingComponent from './holding_component'
import AddHoldingComponent from './add_holding_component'
import { CreateHoldingModel } from "../models/holding_model"

type Props = {
  portfolio: PortfolioViewModel | null
}

export default function PortfolioComponent({ portfolio }: Props) {
  const { user } = useUser()
  const [holdings, setHoldings] = useState<HoldingView[]>([])
  const [loading, setLoading] = useState(true)
  const [expanded, setExpanded] = useState(false)
  const [adding, setAdding] = useState(false)

  useEffect(() => {
    if (portfolio == null || user == null) return

    let cancelled = false
    setLoading(true)

    get_holdings_from_portfolio(user, portfolio)
      .then(data => { if (!cancelled && data != null) setHoldings(data) })
      .catch(console.error)
      .finally(() => { if (!cancelled) setLoading(false) })

    return () => { cancelled = true }
  }, [user, portfolio])

  if (portfolio == null || user == null) return <p>No portfolios yet.</p>

  async function handleAdd(ticker: string) {
    if (portfolio == null || user == null)
      return
    const holdingToCreate = new CreateHoldingModel(portfolio.id, ticker)
    await create_holding(holdingToCreate, user)
    const data = await get_holdings_from_portfolio(user, portfolio)
    if (data != null) 
      setHoldings(data)
    setAdding(false)

  }

  return (
    <div>
      <button onClick={() => setExpanded(e => !e)} aria-expanded={expanded}>
        {expanded ? "▾" : "▸"} {portfolio.name}
      </button>

      {expanded && (
        loading ? <p>Loading…</p> : (
          <>
            {adding
              ? <AddHoldingComponent onAdd={handleAdd} onCancel={() => setAdding(false)} />
              : <button onClick={() => setAdding(true)}>Add Holding</button>}
            <ul>
              {holdings.map(holding => (
                <HoldingComponent key={holding.holdingID} holding={holding} />
              ))}
            </ul>
          </>
        )
      )}
    </div>
  )
}