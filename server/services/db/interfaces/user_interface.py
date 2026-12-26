from typing import Protocol
from models.db.user_models import DBUserIn, DBUserToCheckOut, DBUserOut

class UserDB(Protocol):
    def create_user(self, new_user: DBUserIn) -> DBUserOut | None:
        raise NotImplementedError

    def get_user(self, username: str) -> DBUserToCheckOut | None:
        raise NotImplementedError