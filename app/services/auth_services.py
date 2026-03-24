from app.db.fake_db import USERS_DB, USER_ID_COUNTER
from app.core.security import create_access_token
from app.exceptions import RequestError, LoginError
from app.services.utils import valid_data


def create_user(email: str, password: str, role: str):
    valid_data(email, 5, 100)
    valid_data(password, 8, 50)

    global USER_ID_COUNTER
    data_user = {
        "id": USER_ID_COUNTER,
        "email": email,
        "password": password,
        "role": role,
    }

    if any(d["email"] == email for d in USERS_DB):
        raise RequestError()

    USERS_DB.append(data_user)
    USER_ID_COUNTER += 1

    return data_user


def authenticate_user(email: str, password: str):
    valid_data(email, 5, 100)
    valid_data(password, 8, 50)

    user = next(
        (
            data
            for data in USERS_DB
            if data["email"] == email and data["password"] == password
        ),
        None,
    )
    if user is None:
        raise LoginError()

    token_data = {"sub": user["id"], "role": user["role"]}
    return create_access_token(token_data)
