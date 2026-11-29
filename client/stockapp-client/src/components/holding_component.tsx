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
        <p>{holding.ticker}, {holding.currentPrice.toFixed(2)}</p>
        <p>{holding.shares}, {holding.avgPrice.toFixed(2)}, {holding.totalPrice.toFixed(2)}</p>
        <button onClick={() => setAdding(true)}>Add Transaction</button>
        {adding && (
          <AddTransactionComponent
            holdingId={holding.holdingID}
            onClose={() => setAdding(false)}
            onAdded={onChanged}
          />
        )}
    </div>
  )
}
