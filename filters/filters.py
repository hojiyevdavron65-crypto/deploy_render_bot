from data.config import ADMINS
from aiogram.filters import Filter
from aiogram import types


#Adminni tekshiruvchi filter
class IsAdminFilter(Filter):
    async def __call__(self,message: types.Message)->bool:
        return str(message.from_user.id) in ADMINS