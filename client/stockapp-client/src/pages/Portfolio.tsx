import { useState, useEffect } from 'react'
import type { SubmitEvent } from 'react'
import { create_portfolio, get_portfolios_for_user } from '../controllers/portfolio_controller'
import { useUser } from '../controllers/global_controller'
import { CreatePortfolioModel, PortfolioViewModels } from '../models/portfolio_model'
import PortfolioList from '../components/portfolio_list_component'

function Portfolio() {
  const { user } = useUser()
  const [portfolioName, setportfolioName] = useState("")
  const [portfolios, setPortfolios] = useState<PortfolioViewModels | null>(null)

  useEffect(() => {
    get_portfolios_for_user(user).then(setPortfolios).catch(console.error)
  }, [user])


  async function createPortfolio(e: SubmitEvent<HTMLFormElement>) {
    e.preventDefault() // stop the page from reloading on submit
    if (user == null)
      return

    const newPortfolio = new CreatePortfolioModel(portfolioName, user.id)
    await create_portfolio(newPortfolio, user)
  }

  return (
    <>
    <div>
      <h1>
        Portfolios
      </h1>
    </div>

    <form onSubmit={createPortfolio}>
      <p>Create Portfolio</p>
      <label htmlFor="portfolioName">Portfolio Name:</label>
      <input
        type="text"
        id="portfolioName"
        value={portfolioName}
        onChange={e => setportfolioName(e.target.value)}
      />

      <button type="submit">Create Portfolio</button>
    </form>

    <PortfolioList portfolios={portfolios} />

    </>
  )
}

export default Portfolio