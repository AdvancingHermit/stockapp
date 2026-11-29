export class UserRegisterModel {
    username: string
    password: string

  constructor(username: string, password: string) {
    this.username = username
    this.password = password
  }
}

export class UserLoggedInModel {
    readonly userId: number
    username: string
    sessionToken: string

  constructor(userId: number, username: string, sessionToken: string) {
    this.userId = userId
    this.username = username
    this.sessionToken = sessionToken
  }

  get id(): number {
    return this.userId
  }
}