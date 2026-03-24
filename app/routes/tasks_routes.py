from fastapi import APIRouter, Depends
from app.dependencies.auth_dependecies import get_current_user
from app.services.tasks_services import (
    create_tasks_service,
    get_tasks_service,
    delete_task,
    update_task_service,
)
from app.schemas.tasks_schemas import CreateTask, UpdateTask

router = APIRouter()


@router.post("/tasks", status_code=201)
def create_task(payload: CreateTask, current_user: dict = Depends(get_current_user)):
    return create_tasks_service(
        payload.title, payload.description, current_user["user_id"]
    )


@router.get("/tasks")
def get_task(current_user: dict = Depends(get_current_user)):
    return get_tasks_service(
        id_task=None, id_user=current_user["user_id"], role=current_user["role"]
    )


@router.get("/tasks/{id_task}")
def get_tasks(id_task: int, current_user: dict = Depends(get_current_user)):

    return get_tasks_service(
        id_task=id_task, id_user=current_user["user_id"], role=current_user["role"]
    )


@router.patch("/tasks/{id_task}")
def update_task(
    id_task: int, payload: UpdateTask, current_user: dict = Depends(get_current_user)
):
    return update_task_service(
        id_task,
        payload.title,
        payload.description,
        current_user["user_id"],
        current_user["role"],
    )


@router.delete("/tasks/{id_task}", status_code=204)
def delete(id_task: int, current_user: dict = Depends(get_current_user)):
    delete_task(id_task, current_user["user_id"], current_user["role"])


# def handle_tasks_error(func):
#     try:
#         return func()
#     except TaskPermitionError:
#         raise HTTPException(status_code=403, detail="Not authorized")
#     except TaskNotFoundError:
#         raise HTTPException(status_code=404, detail="Task not found")
