from pydantic import BaseModel


class RegisterUser(BaseModel):
    email: str
    password: str
    role: str


class LoginUser(BaseModel):
    email: str
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str
