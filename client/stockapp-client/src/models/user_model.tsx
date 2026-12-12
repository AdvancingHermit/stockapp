export class UserRegisterModel {
    username: string
    password: string

  constructor(username: string, password: string) {
    this.username = username
    this.password = password
  }
}

export class UserLoggedInModel {
    readonly user_id: number
    username: string
    session_token: string

  constructor(user_id: number, username: string, session_token: string) {
    this.user_id = user_id
    this.username = username
    this.session_token = session_token
  }

  get id(): number {
    return this.user_id
  }
}