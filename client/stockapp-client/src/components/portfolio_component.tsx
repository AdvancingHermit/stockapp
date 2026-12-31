import { useEffect, useState } from "react"
import { HoldingView } from '../models/holding_view_model'
import { useUser } from '../controllers/global_controller'
import { PortfolioViewModel } from '../models/portfolio_model'
import { get_holdings_from_portfolio } from '../controllers/holdings_controller'
import { Datagrid, DatagridCellType } from './generics/datagrid'
import AddHoldingComponent from './add_holding_component'
import AddTransactionComponent from './add_transaction_component'
import Expander from './generics/expander'

type Props = {
  portfolio: PortfolioViewModel | null
}

export default function PortfolioComponent({ portfolio }: Props) {
  const { user } = useUser()
  const [holdings, setHoldings] = useState<HoldingView[]>([])
  const [loading, setLoading] = useState(true)
  const [holdingAdding, holdingSetAdding] = useState(false)
  const [transactionAdding, transactionSetAdding] = useState(false)
  const [currentHoldingId, setCurrentHoldingId] = useState<number | null>(null)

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

  return (
    <div>
      <Expander header={portfolio.portfolio_name}>
        {(loading ? <p>Loading…</p> : (
          <>
            <button onClick={() => holdingSetAdding(true)}>Add Holding</button>
            <AddHoldingComponent portfolioId={portfolio.portfolio_id} canShow={[holdingAdding, holdingSetAdding]} />

            <Datagrid key={portfolio.portfolio_id} 
              items={holdings} id={portfolio.portfolio_id}
              columns={[
                {header: "Ticker", binding: {propertyBinding: "ticker", cellType: DatagridCellType.Text} },
                {header: "Shares", binding: {propertyBinding: "shares", cellType: DatagridCellType.Text} },
                {header: "Avg Cost", binding: {propertyBinding: "avg_price", cellType: DatagridCellType.Amount} },
                {header: "Current Price", binding: {propertyBinding: "current_price", cellType: DatagridCellType.Amount} },
                {header: "Total Cost", binding: {propertyBinding: "total_price", cellType: DatagridCellType.Amount} },

                {header: "1 Day Change %", binding: {propertyBinding: "one_day_change_perc", cellType: DatagridCellType.Percentage, shouldSignColor: true} },
                {header: "1 Day Change", binding: {propertyBinding: "one_day_change", cellType: DatagridCellType.Amount, shouldSignColor: true} },
                {header: "Total Change %", binding: {propertyBinding: "total_change_perc", cellType: DatagridCellType.Percentage, shouldSignColor: true} },
                {header: "Total Change", binding: {propertyBinding: "total_change", cellType: DatagridCellType.Amount, shouldSignColor: true} },
                
                {header: "Add Transaction",  binding: {cellType: DatagridCellType.Button, label: "Add", onClick: (holding) => {setCurrentHoldingId(holding.holding_id); transactionSetAdding(true);} }}
              ]} >  
            </Datagrid>
          </>
        ))}  
      </Expander>

      <AddTransactionComponent
        holdingId={currentHoldingId}
        canShow={[transactionAdding, transactionSetAdding]}
      />
    </div>
  )
}