from app.exceptions import InsertDataError


def valid_data(data: str, size_min: int, size_max: int):
    if data is None or not data.strip():
        raise InsertDataError("Title must be between 3 and 50 characters")

    elif len(data) > size_max or len(data) < size_min:
        raise InsertDataError("Title must be between 3 and 50 characters")


# def not_dupliicate_task(data_base: dict, id_task: int):
#     if any(d["id"] == id_task for d in data_base):
#         raise DuplicateTaskError()
