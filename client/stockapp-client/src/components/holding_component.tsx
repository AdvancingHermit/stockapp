import { useState } from 'react'
import { HoldingView } from '../models/holding_view_model'
import AddTransactionComponent from './add_transaction_component'

type Prop = {
  holding: HoldingView | null
  onChanged?: () => void   // called after a transaction is added, so the parent can refresh
}

export default function HoldingComponent({ holding, onChanged }: Prop) {
  const [adding, setAdding] = useState(false)

  if (holding == null)
    return <p>No holding.</p>

  return (
    <div>
        <p>{holding.ticker}, {holding.current_price.toFixed(2)}</p>
        <p>{holding.shares}, {holding.avg_price.toFixed(2)}, {holding.total_price.toFixed(2)}</p>
        <button onClick={() => setAdding(true)}>Add Transaction</button>
        {adding && (
          <AddTransactionComponent
            holdingId={holding.holding_id}
            onClose={() => setAdding(false)}
            onAdded={onChanged}
          />
        )}
    </div>
  )
}
