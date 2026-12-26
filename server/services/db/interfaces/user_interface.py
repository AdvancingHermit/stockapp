from typing import Protocol
from models.db.user_models import UserIn, UserToCheck, UserOut

class UserDB(Protocol):
    def create_user(self, new_user: UserIn) -> UserOut | None:
        raise NotImplementedError

    def get_user(self, username: str) -> UserToCheck | None:
        raise NotImplementedError