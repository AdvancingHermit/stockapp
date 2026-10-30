import { useState } from 'react'
import type { SubmitEvent } from 'react'
import { create_user } from '../controllers/user_controller'
import { UserRegisterModel } from '../models/user_model'

function Register() {
  const [username, setUsername] = useState("")
  const [password, setPassword] = useState("")

  async function registerUser(e: SubmitEvent<HTMLFormElement>) {
    e.preventDefault() // stop the page from reloading on submit

    const userToLogin = new UserRegisterModel(username, password)
    const res: any = await create_user(userToLogin)

    if (res === null)
      console.log("Err")
    else
      console.log(res)
  }

  return (
    <>
      <div>
        <h1>Register</h1>
      </div>

      <form onSubmit={registerUser}>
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

        <button type="submit">Register</button>
      </form>
    </>
  )
}

export default Register