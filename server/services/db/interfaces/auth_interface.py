from typing import Protocol

class DBAuth(Protocol):
    def create_user_session_token(self, userID: float) -> str | None:
        raise NotImplementedError
    
    def update_user_session_token(self, userID: float) -> str | None:
        raise NotImplementedError

    def auth_user_session_token(self, userID: float, sessionToken: str) -> bool:
        raise NotImplementedError

    def auth_portfolio_session_token(self, portfolioID: float, sessionToken: str) -> bool:
        raise NotImplementedError

    def auth_holding_session_token(self, holdingID: float, sessionToken: str) -> bool:
        raise NotImplementedError