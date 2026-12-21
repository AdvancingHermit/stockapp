import { useEffect, useState } from "react"
import { HoldingView } from '../models/holding_view_model'
import { useUser } from '../controllers/global_controller'
import { PortfolioViewModel } from '../models/portfolio_model'
import { get_holdings_from_portfolio } from '../controllers/holdings_controller'
import { Datagrid, DatagridCellType } from './generics/datagrid'
import HoldingComponent from './holding_component'
import AddHoldingComponent from './add_holding_component'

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

  async function refreshHoldings() {
    if (portfolio == null || user == null)
      return
    const data = await get_holdings_from_portfolio(user, portfolio)
    if (data != null)
      setHoldings(data)
  }

  return (
    <div>
      <button onClick={() => setExpanded(e => !e)} aria-expanded={expanded}>
        {expanded ? "▾" : "▸"} {portfolio.portfolio_name}
      </button>

      {expanded && (
        loading ? <p>Loading…</p> : (
          <>
            <button onClick={() => setAdding(true)}>Add Holding</button>
            {adding && (
              <AddHoldingComponent
                portfolioId={portfolio.portfolio_id}
                onClose={() => setAdding(false)}
                onAdded={() => { refreshHoldings().catch(console.error) }}
              />
            )}

            <Datagrid key={portfolio.portfolio_id} 
              items={holdings}
              columns={[
                {header: "Ticker", binding: {propertyBinding: "ticker", cellType: DatagridCellType.Text} },
                {header: "Avg Cost", binding: {propertyBinding: "avg_price", cellType: DatagridCellType.Amount} },
                {header: "Current Price", binding: {propertyBinding: "current_price", cellType: DatagridCellType.Amount} }
              ]} >  
            </Datagrid>

            <ul>
              {holdings.map(holding => (
                <HoldingComponent
                  key={holding.holding_id}
                  holding={holding}
                  onChanged={() => { refreshHoldings().catch(console.error) }}
                />
              ))}
            </ul>
          </>
        )
      )}
    </div>
  )
}