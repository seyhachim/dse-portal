from app.models.user import User
from app.repositories.users import UserRepository
from app.schemas.users import UserCreate


class UserService:
    def __init__(self, users: UserRepository):
        self.users = users

    def create_user(self, payload: UserCreate) -> User:
        return self.users.add(User(**payload.model_dump()))

    def list_users(self) -> list[User]:
        return self.users.list()
