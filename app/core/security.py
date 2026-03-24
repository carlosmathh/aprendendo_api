from datetime import datetime, timedelta, timezone
from jwt import decode, encode, InvalidTokenError
import os
from dotenv import load_dotenv

base_path = os.path.dirname(__file__)
dotenv_path = os.path.join(base_path, ".env")
load_dotenv(dotenv_path)
SECRET_KEY = os.getenv("JWT_SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")
EXP = 30

print("SECRET_KEY:", SECRET_KEY)
print("ALGORITHM:", ALGORITHM)

import os

print(f"Caminho atual: {os.getcwd()}")
print(f"Arquivos na pasta: {os.listdir('.')}")


def create_access_token(data: dict):
    sub = str(data["sub"])
    role = data["role"]

    exp = datetime.now(timezone.utc) + timedelta(minutes=EXP)

    payload = {"sub": sub, "role": role, "exp": exp}
    return encode(payload, SECRET_KEY, algorithm=ALGORITHM)


def verify_token(token: str):
    if ALGORITHM is None:
        return None
    try:

        data = decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        print("DECODED:", data)
    except InvalidTokenError as e:
        print("ERRO AO DECODAR:", e)
        return None

    data_user = {"sub": data["sub"], "role": data["role"]}
    return data_user
