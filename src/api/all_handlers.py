from src.users.exceptions.auth_exc_handler import auth_exception_handler
from src.users.exceptions.user_exc_handler import user_exception_handler


exception_handlers = [
    user_exception_handler,
    auth_exception_handler,
]
