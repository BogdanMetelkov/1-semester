from decorators import replace_none_with_message


@replace_none_with_message
def get_user_email(user_id: int) -> str | None:
    """Імітує пошук email користувача в базі даних."""
    users_db: dict[int, str] = {
        1: "student@example.com",
        2: "taras@example.com",
    }
    return users_db.get(user_id)
@replace_none_with_message
def empty_action() -> None:
    """Функція, яка виконує дію, але нічого не повертає (повертає None)."""
    pass
def main() -> None:
    """Демонстрація роботи декоратора на різних вхідних даних."""

    existing_user: str | None = get_user_email(1)
    print(f"Користувач ID 1: {existing_user}")
    missing_user: str | None = get_user_email(99)
    print(f"Користувач ID 99: {missing_user}")
    empty_result: None = empty_action()
    print(f"Результат порожньої функції: {empty_result}")
if __name__ == "__main__":
    main()