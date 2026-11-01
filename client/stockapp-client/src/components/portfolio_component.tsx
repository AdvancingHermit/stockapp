import { PortfolioViewModel } from '../models/portfolio_model'

type Props = {
  portfolios: PortfolioViewModel[] | null
}

export default function PortfolioList({ portfolios }: Props) {
  if (portfolios == null || portfolios.length == 0)
    return <p>No portfolios yet.</p>

  return (
    <ul>
      {portfolios.map(portfolio => (
        <li key={portfolio.id}>
          <b>{portfolio.name}</b>
        </li>
      ))}
    </ul>
  )
}