from typing import Protocol

class DBPool(Protocol):
    def create_connection(self):
        raise NotImplementedError

    def close_connection(self):
        raise NotImplementedError

    def get_connection(self):
        raise NotImplementedError