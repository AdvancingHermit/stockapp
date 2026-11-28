import { HoldingView } from '../models/holding_view_model'

type Prop = {
  holding: HoldingView | null
}

export default function HoldingComponent({ holding }: Prop) {
  if (holding == null)
    return <p>No holding.</p>

  return (
    <div>
        <p>{holding.ticker}, {holding.currentPrice.toFixed(2)}</p>
        <p>{holding.shares}, {holding.avgPrice.toFixed(2)}, {holding.totalPrice.toFixed(2)}</p>
    </div>
  )
}