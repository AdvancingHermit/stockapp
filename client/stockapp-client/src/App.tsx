import { Routes, Route, useNavigate } from 'react-router'
import Login from './pages/Login'
import Register from './pages/Register'
import { UserProvider } from './controllers/global_controller'
import Portfolio from './pages/Portfolio'
import './App.css'

function App() {
  const navigate = useNavigate()

  function navigateLogin() {
    navigate("/Login")
  }
  function navigateRegister() {
    navigate("/Register")
  }
  function navigatePortfolio() {
    navigate("/Portfolio")
  }

  return (
    <>

    <UserProvider>

      <div>
        <button type="button" onClick={navigateLogin}>Login</button>
        <button type="button" onClick={navigateRegister}>Register</button>
        <button type="button" onClick={navigatePortfolio}>Portfolio</button>
      </div>

      <Routes>
          <Route path="/" element={<h1>Home</h1>} />
          <Route path="/login" element={<Login />} />
          <Route path="/register" element={<Register />} />
          <Route path="/portfolio" element={<Portfolio />} />
        </Routes>
        
      </UserProvider>

    </>
  )
}

export default App