from fastapi import APIRouter
from app.schemas.auth_schemas import RegisterUser, LoginUser
from app.services.auth_services import create_user, authenticate_user

router = APIRouter()


@router.post("/register")
def register(payload: RegisterUser):
    data_user = create_user(payload.email, payload.password, payload.role)
    return data_user


@router.post("/login")
def login(payload: LoginUser):
    token = authenticate_user(payload.email, payload.password)

    return {"access_token": token, "token_type": "bearer"}
