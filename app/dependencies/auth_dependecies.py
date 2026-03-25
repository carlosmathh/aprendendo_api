from app.core.security import verify_token
from app.db.fake_db import USERS_DB
from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends, HTTPException


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


def get_current_user(token: str = Depends(oauth2_scheme)):
    data = verify_token(token)
    print("TOKEN RECEBIDO:", token)
    if data is None:
        raise HTTPException(status_code=401, detail="Not authenticated")

    user_id = int(data["sub"])

    user_data = next((d for d in USERS_DB if d["id"] == user_id), None)

    if user_data is None:
        raise HTTPException(status_code=401, detail="Not authenticated")

    return {"user_id": user_data["id"], "role": user_data["role"]}
