import asyncio
import logging
import os
import sys

from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from dotenv import load_dotenv

# Завантажуємо змінні середовища з файлу .env
load_dotenv()

# Ініціалізуємо диспетчер
dp = Dispatcher()


@dp.message(CommandStart())
async def handle_start(message: types.Message) -> None:
    """Обробник команди /start."""
    user_name: str = message.from_user.first_name if message.from_user else "користувачу"
    await message.answer(
        f"Привіт, {user_name}! Я ехо-бот для Лабораторної №7.\n"
        "Надішли мені будь-яке повідомлення, і я його повторю."
    )


@dp.message()
async def handle_echo(message: types.Message) -> None:
    """Відповідає користувачу копією його повідомлення (текст, фото, стікери тощо)."""
    try:
        # send_copy дозволяє віддзеркалити не лише текст, а й медіафайли чи стікери
        await message.send_copy(chat_id=message.chat.id)
    except TypeError:
        await message.answer("Цей тип повідомлення не підтримується для копіювання.")
    except Exception as error:
        logging.error(f"Помилка під час відправки ехо-повідомлення: {error}")


async def main() -> None:
    """Основна асинхронна функція ініціалізації та запуску бота."""
    bot_token: str | None = os.getenv("BOT_TOKEN")

    if not bot_token:
        logging.critical("Помилка: Змінна BOT_TOKEN не знайдена у файлі .env!")
        sys.exit(1)

    bot = Bot(token=bot_token)

    try:
        logging.info("Ехо-бота успішно запущено...")
        # Видаляємо накопичені апдейти за час офлайну та запускаємо polling
        await bot.delete_webhook(drop_pending_updates=True)
        await dp.start_polling(bot)
    finally:
        await bot.session.close()


# Обов'язкова точка входу
if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        stream=sys.stdout,
    )
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logging.info("Роботу бота зупинено користувачем.")