import asyncio
from os import getenv

from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message
from mistralai.client import Mistral
from dotenv import load_dotenv

load_dotenv()

api_key = getenv("MISTRAL_API_KEY")
model = "mistral-medium-latest"

client = Mistral(api_key=api_key)

TOKEN = getenv("BOT_TOKEN")

dp = Dispatcher()


# Command handler
@dp.message(Command("start"))
async def command_start_handler(message: Message) -> None:
    await message.answer("Hello! I'm a bot created with aiogram.")


@dp.message(lambda msg: msg.text)
async def mistral_ai(message: Message) -> None:
    chat_response = client.chat.complete(
        model=model,
        messages=[
            {
                "role": "system",
                "content": "Отвечай только на вопросы по играм",
            },
            {
                "role": "user",
                "content": message.text,
            },
        ]
    )
    await message.answer(chat_response.choices[0].message.content, parse_mode="Markdown")


# Run the bot
async def main() -> None:
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
