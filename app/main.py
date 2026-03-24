from dotenv import load_dotenv

load_dotenv("./.env", override=True)


from app.exceptions import (
    TaskNotFoundError,
    TaskPermissionError,
    RequestError,
    LoginError,
    InsertDataError,
)
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from app.routes.auth_routes import router as router_auth
from app.routes.tasks_routes import router as router_tasks
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()

app.include_router(router_auth)
app.include_router(router_tasks)
origins = ["http://127.0.0.1:8000", "http://127.0.0.1:5500"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods="*",
    allow_headers="*",
)


@app.post("/health")
def health():
    return {"status": "online"}


@app.exception_handler(TaskNotFoundError)
async def task_not_found_handle(request: Request, exc: TaskNotFoundError):
    return JSONResponse(status_code=404, content={"detail": "Task not found"})


@app.exception_handler(TaskPermissionError)
async def task_not_permission_handle(request: Request, exc: TaskPermissionError):
    return JSONResponse(status_code=403, content={"detail": "Not authorized"})


@app.exception_handler(RequestError)
async def resquest_handle(request: Request, exc: RequestError):
    return JSONResponse(status_code=400, content={"detail": "Bad request"})


@app.exception_handler(LoginError)
async def login_handle(request: Request, exc: LoginError):
    return JSONResponse(status_code=401, content={"detail": "Login error"})


@app.exception_handler(InsertDataError)
async def insert_data_handle(request: Request, exc: InsertDataError):
    return JSONResponse(status_code=400, content={"detail": str(exc)})
