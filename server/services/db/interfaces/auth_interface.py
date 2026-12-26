from typing import Protocol

class DBAuth(Protocol):
    def create_user_session_token(self, userID: float) -> str:
        raise NotImplementedError
    
    def update_user_session_token(self, userID: float) -> str:
        raise NotImplementedError

    def auth_user_session_token(self, userID: float, sessionToken: float) -> bool:
        raise NotImplementedError

    def auth_portfolio_session_token(self, portfolioID: float, sessionToken: float) -> bool:
        raise NotImplementedError

    def auth_holding_session_token(self, holdingID: float, sessionToken: float) -> bool:
        raise NotImplementedError