import { useState } from 'react'
import type { SubmitEvent } from 'react'
import { check_user } from '../controllers/user_controller'
import { useUser } from '../controllers/global_controller'
import { UserRegisterModel, type UserLoggedInModel } from '../models/user_model'

function Login() {
  const [username, setUsername] = useState("")
  const [password, setPassword] = useState("")
  const { setUser } = useUser();

  async function logUserIn(e: SubmitEvent<HTMLFormElement>) {
    e.preventDefault() // stop the page from reloading on submit

    const userToLogin = new UserRegisterModel(username, password)
    const res: UserLoggedInModel | null = await check_user(userToLogin)
    if (res) 
        setUser(res);
  }

  return (
    <>
      <div>
        <h1>Login</h1>
      </div>

      <form onSubmit={logUserIn}>
        <label htmlFor="username">Username:</label>
        <input
          type="text"
          id="username"
          value={username}
          onChange={e => setUsername(e.target.value)}
        />

        <label htmlFor="password">Password:</label>
        <input
          type="password"
          id="password"
          value={password}
          onChange={e => setPassword(e.target.value)}
        />

        <button type="submit">Login</button>
      </form>
    </>
  )
}

export default Login