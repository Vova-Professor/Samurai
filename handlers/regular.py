from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command

router = Router(name='regular')

@router.message(Command('help'))
async def help(message: Message):
    help_txt = (
    "<b>/help</b> - list of commands and their definition\n"
    "<b>/tsuiho</b> - kick user (they can connect later)\n"
    "<b>/shisai</b> - bans user\n"
    "<b>/pardon @username</b> - unbans user\n"
    "<b>/hirakiri</b> - bot bans himself :("
    )
    await message.answer(help_txt, parse_mode="HTML")