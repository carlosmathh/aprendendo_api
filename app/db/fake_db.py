ROLE_ADMIN = "admin"
ROLE_USER = "user"


USERS_DB = [
    {"id": 1, "email": "carlos@gmail.com", "password": "12345678", "role": ROLE_ADMIN},
    {"id": 2, "email": "antonio@gmail.com", "password": "12345678", "role": ROLE_USER},
]
TASKS_DB = [
    {
        "id": 1,
        "title": "Estudar Auth",
        "description": "me aprofundar nos estudos de api com auth",
        "user_id": 1,
    },
    {
        "id": 2,
        "title": "Estudar Role",
        "description": "me aprofundar nos estudos de api com role",
        "user_id": 2,
    },
]

USER_ID_COUNTER = 3
TASK_ID_COUNTER = 3
