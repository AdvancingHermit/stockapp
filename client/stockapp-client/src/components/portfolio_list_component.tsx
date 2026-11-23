import type { PortfolioViewModel } from '../models/portfolio_model'
import PortfolioComponent from './portfolio_component'

type Props = {
  portfolios: PortfolioViewModel[] | null
}

export default function PortfolioList({ portfolios }: Props) {
  if (portfolios == null || portfolios.length == 0)
    return <p>No portfolios yet.</p>

  return (
    <ul>
      {portfolios.map(portfolio => (
        <PortfolioComponent key={portfolio.id} portfolio={portfolio} />
      ))}
    </ul>
  )
}