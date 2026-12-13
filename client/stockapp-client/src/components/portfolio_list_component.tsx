import type { PortfolioViewModels } from '../models/portfolio_model'
import PortfolioComponent from './portfolio_component'

type Props = {
  portfolios: PortfolioViewModels | null
}

export default function PortfolioList({ portfolios }: Props) {
  if (portfolios == null || portfolios.portfolios.length == 0)
    return <p>No portfolios yet.</p>

  return (
    <ul>
      {portfolios.portfolios.map(portfolio => (
        <PortfolioComponent key={portfolio.portfolio_id} portfolio={portfolio} />
      ))}
    </ul>
  )
}