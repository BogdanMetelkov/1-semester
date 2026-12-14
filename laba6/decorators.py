from functools import wraps
from typing import Any, Callable


def replace_none_with_message(func: Callable[..., Any]) -> Callable[..., Any]:
    """
    Декоратор, який перевіряє результат роботи функції.
    Якщо функція повертає None, замінює його на рядок 'Немає даних'.
    """
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        try:
            result: Any = func(*args, **kwargs)
            if result is None:
                return "Немає даних"
            return result
        except Exception as error:
            print(f"Помилка під час виконання функції '{func.__name__}': {error}")
            raise

    return wrapper