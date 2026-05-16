from fastapi import APIRouter

from app.api.dependencies import DbSession
from app.repositories.users import UserRepository
from app.schemas.users import UserCreate, UserRead
from app.services.users import UserService

router = APIRouter()


@router.get("", response_model=list[UserRead])
def list_users(db: DbSession):
    return UserService(UserRepository(db)).list_users()


@router.post("", response_model=UserRead)
def create_user(payload: UserCreate, db: DbSession):
    return UserService(UserRepository(db)).create_user(payload)
