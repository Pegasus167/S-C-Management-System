class UserRepository:
    def __init__(self):
        self._users = []

    def get_by_email(self, email: str):
        return next((u for u in self._users if u["email"] == email), None)

    def create(self, user: dict):
        self._users.append(user)
        return user
