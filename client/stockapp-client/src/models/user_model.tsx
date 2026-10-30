export class UserRegisterModel {
    userName: string
    password: string

  constructor(userName: string, password: string) {
    this.userName = userName
    this.password = password
  }
}

export class UserLoggedInModel {
    private userID: number
    userName: string

  constructor(userID: number, userName: string) {
    this.userID = userID
    this.userName = userName
  }

  get id(): number {
    return this.userID
  }
}