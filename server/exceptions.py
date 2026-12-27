#https://en.wikipedia.org/wiki/List_of_HTTP_status_codes

class BaseAppException(Exception):
    def __init__(self, message: str, status_code: int):
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)

class UsernameAlreadyExists(BaseAppException):
    def __init__(self):
        super().__init__("Username already exists", 403)

class AuthFailed(BaseAppException):
    def __init__(self):
        super().__init__("Wrong authorization token", 401)

class WrongCredentials(BaseAppException):
    def __init__(self):
        super().__init__("Wrong username or password", 401)