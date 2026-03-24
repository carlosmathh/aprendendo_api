from pydantic import BaseModel


class Task(BaseModel):
    id: int
    title: str | None
    description: str | None
    user_id: int


class CreateTask(BaseModel):
    title: str
    description: str


class UpdateTask(BaseModel):
    title: str | None
    description: str | None
