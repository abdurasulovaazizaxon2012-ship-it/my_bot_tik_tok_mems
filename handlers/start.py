from aiogram import Router, F
from aiogram.types import Message
from datetime import datetime
from aiogram.filters.command import CommandStart, Command

router = Router()

@router.message(CommandStart())
async def command_start(message: Message):
    await message.answer("Assalomu alaykum")


@router.message(Command("help"))
async def command_help(message: Message):
    await message.reply("Salom sizga nima yordam bera olaman")

@router.message(Command("about"))
async def command_about(message: Message):
    await message.answer("Salom! Mening ismim Nodira. Men hozir Zamin Xalqaro maktabida o'qiyman")

@router.message(Command("time"))
async def command_time(message: Message):
    sana = datetime.now().strftime("%Y-%m-%d")
    vaqt = datetime.now().strftime("%H-%M-%S")
    await message.answer(f"Hozir: {sana}\n vaqt: {vaqt}")

@router.message(F.text)
async def get_text(message: Message):
    if message.text[0].isdigit():
        code = eval(message.text)
        await message.answer(f"{message.text} = {code}")
    elif message.text.lower() == "salom":
        await message.reply("Va alaykum assalom")