from aiogram import Router, F
from aiogram.types import Message
from sql import *
import asyncio

router = Router(name='check')

@router.message(F.text.contains('https://') | F.text.contains('http://'))
async def moderate_links(message: Message):
    sender = await message.chat.get_member(message.from_user.id)
    if sender.status in ("administrator", "creator"):
        return
    
    phrases = [
        "Hey-hey you... What a dishonor!! Your letter violates the CODE of thatsanctuary",
        "You test my katana's patience... Another step and I shall strike!",
        "That's it... GET OUT FROM OUR DOJO!!!"
    ]
    user_id = message.from_user.id
    chat_id = message.chat.id
    username = message.from_user.username
    current_warnings = await get_user_warnings(user_id, chat_id)
    new_count = current_warnings + 1

    try:
        await message.delete()
        if (new_count >= 3):
            await safe_user(username, user_id, chat_id, ban_links=0, is_banned=True)
            await message.chat.ban(user_id=message.from_user.id)
            return

        
        await safe_user(username, user_id, chat_id, ban_links=new_count, is_banned=False)

        phrase = min(current_warnings, len(phrases) - 1)
        warning = await message.answer(phrases[phrase])
        await asyncio.sleep(5)
        try:
            await warning.delete()
        except Exception:
            pass


    except Exception as e:
        print(e)