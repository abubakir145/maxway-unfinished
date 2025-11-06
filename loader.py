from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from database.db_api import Database


TOKEN = "8474776678:AAHTeu_8lyJ_d0kVTCWvJeFEbMa8ZMtHzPw"
ADMIN = 5807065895
dp = Dispatcher()
baza = Database('database/main.db')
bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))


