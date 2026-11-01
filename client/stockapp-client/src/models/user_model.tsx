export class UserRegisterModel {
    username: string
    password: string

  constructor(username: string, password: string) {
    this.username = username
    this.password = password
  }
}

export class UserLoggedInModel {
    private user_id: number
    username: string
    token: string

  constructor(user_id: number, username: string, token: string) {
    this.user_id = user_id
    this.username = username
    this.token = token
  }

  get id(): number {
    return this.user_id
  }
}