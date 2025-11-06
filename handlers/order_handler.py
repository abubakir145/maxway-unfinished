import re

from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram import F

from loader import dp, baza
from states.user_states import OredrStatess
from keyboards.inline.order_menu import get_pickup_type_kb

@dp.callback_query(F.data == 'oredr')
async def order_handler(call: CallbackQuery, state: FSMContext):
    await call.message.answer(" ismingizni kiriting:")
    await call.answer("malumotlarni toldiring")
    await state.set_state(OredrStatess.name)


@dp.message(OredrStatess.name)
async def order_name_handler(message: Message, state: FSMContext):
    name = message.text
    await state.update_data({'name': name})
    await message.answer("telefon raqamingizni kiriting:")

    await state.set_state(OredrStatess.phone_number)


@dp.message(OredrStatess.phone_number)
async def order_phone_handler(message: Message, state: FSMContext):
    text = message.text
    pattern = r'^(?:\+?998[\s\-]?)?(?:\(?\d{2}\)?[\s\-]?)?\d{3}[\s\-]?\d{2}[\s\-]?\d{2}$'
    pattern = re.compile(pattern)
    if bool(pattern.match(text)):
        await state.update_data({'phone_number': text})
        await message.answer(" yetkazib berish yoki olib ketish",reply_markup=get_pickup_type_kb())
        await state.set_state(OredrStatess.pickup_type)
    else:
        await message.answer("mahaliy operator raqamlarini kiriting")



@dp.callback_query(OredrStatess.pickup_type)
async def pickup_type_handler(call: CallbackQuery, state: FSMContext):
    pickup_type = call.data
    if pickup_type == '':
        pass
    elif pickup_type == 'yetkazib berish':
        pass
