from aiogram import Router, F
from aiogram.types import Message

router = Router()


IMAGE = "https://img.magnific.com/premium-photo/young-beautiful-blonde-woman-wearing-casual-sweater-red-isolated-background-approving-doing-positive-gesture-with-hand-thumbs-up-smiling-happy-success-winner-gesture_839833-36508.jpg"


@router.message(F.photo)
async def get_photo(message: Message):
    await message.answer_photo(IMAGE, caption="Zo'rrr")

@router.message(F.sticker)
async def command_sticker(message: Message):
    await message.answer_sticker(message.sticker.file_id)