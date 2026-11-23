import { HoldingView } from '../models/holding_view_model'

type Prop = {
  holding: HoldingView | null
}

export default function HoldingComponent({ holding }: Prop) {
  if (holding == null)
    return <p>No holding.</p>

  return (
    <div>
        <p>{holding.ticker}</p>
        <p>{holding.shares}</p>
        <p>{holding.avgPrice}</p>
        <p>{holding.totalPrice}</p>
    </div>
  )
}