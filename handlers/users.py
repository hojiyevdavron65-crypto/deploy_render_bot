from aiogram import Router,types
from aiogram.filters import Command
from filters.filters import IsAdminFilter

user_router=Router()



#Adminlar uchun
@user_router.message(Command('start'),IsAdminFilter())
async def start_function(message: types.Message):
    await message.answer(f"Assalomu alaykum Boss! Keldingizmi?")

@user_router.message(Command('start'))
async def start_function(message: types.Message):
    await message.answer(f"Assalomu alaykum {message.from_user.first_name}! Xush kelibsiz bizning botimizga!")

