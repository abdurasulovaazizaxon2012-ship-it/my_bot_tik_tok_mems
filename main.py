import os
import logging
import asyncio

from dotenv import load_dotenv
from aiogram.types import Message
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart, Command

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")
dp = Dispatcher()

IMAGE = "https://img.magnific.com/premium-photo/young-beautiful-blonde-woman-wearing-casual-sweater-red-isolated-background-approving-doing-positive-gesture-with-hand-thumbs-up-smiling-happy-success-winner-gesture_839833-36508.jpg"

sticker = "https://i.pinimg.com/736x/ed/69/42/ed694204a6c62fdcf0f162ed2e834078.jpg"


@dp.message(CommandStart())
async def command_start(message: Message):
    await message.answer("Assalomu alaykum")


@dp.message(CommandStart())
async def command_help(message: Message):
    await message.answer("sixga nima yordam berolaman🙃")


@dp.message(Command("help"))
async def command_help(message: Message):
    await message.answer("mana shu vaqat toshkentda⏱🕑")


@dp.message(Command("about"))
async def about(message: Message):
    await message.answer(
        "Man tik tokda gi mem larni osson lik bilan tobib berish uchun ishlatilaman, yordam kerak bolasa bemalol,manga murojat qilsangiz boladi🙃")


@dp.message(F.text)
async def get_text(message: Message):
    if message.text == "salom":
        await message.reply("va alaykum salom, nima yordam kerak")
    elif message.text.lower() == "hi":
        await message.reply("hi😃")

    elif message.text == "axmoq":
        await message.reply(f"ozinsan sote kalla {message.from_user.first_name}🤬")

    elif message.text.lower() == "ozing xaqingda malumot ber ":
        await message.reply(
            "Man tik tokda gi mem larni osson lik bilan tobib berish uchun ishlatilaman, yordam kerak bolasa bemalol,manga murojat qilsangiz boladi🙃")


@dp.message(F.photo)
async def get_photo(message: Message):
    await message.answer_photo(IMAGE, caption="zorrr")


@dp.message(F.sticker)
async def get_sticker(message: Message):
    await message.answer_sticker(message.sticker.file_id)


async def main():
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
