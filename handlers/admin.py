from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command, CommandObject
from sql import *
import asyncio

router = Router(name='admin_commands')

@router.message(Command('tsuiho'))
async def kick(message: Message, command: CommandObject):
    sender = await message.chat.get_member(message.from_user.id)
    if sender.status not in ("administrator", "creator"):
        return

    target_id = None
    target_username = None
    if command.args:
        args = command.args.split(" ")
        target_username = args[0].lstrip("@")
        target_id = await get_id_by_username(target_username)

        if not target_id:
            await message.answer("侍 Can't find a peasant... Maybe you should try to reply on target message.")
            return
    elif message.reply_to_message:
        target_username = message.reply_to_message.from_user.username or str(message.reply_to_message.from_user.id)
        target_id = message.reply_to_message.from_user.id
    else:
        await message.answer("Oh probably you mean /tsuiho, sir.\nUsage:\nAnswer to target user message and type /tsuiho.\nType /tsuiho @username")
        return
    try:
        await message.answer(f"侍 Omaewa mou shindeiru! @{target_username} has been cast out from the clan bounds...", parse_mode="HTML")
        await message.chat.ban(user_id=target_id)
        await message.chat.unban(user_id=target_id)
    except Exception as e:
        print(e)


@router.message(Command("shisai"))
async def ban(message: Message, command: CommandObject):
    sender = await message.chat.get_member(message.from_user.id)
    if sender.status not in ("administrator", "creator"):
        return

    target_id = None
    target_username = None
    if command.args:
        args = command.args.split(" ")
        target_username = args[0].lstrip("@")
        target_id = await get_id_by_username(target_username)
        if not target_id:
            await message.answer("Can't find a peasant... Maybe you should try to reply on target message.")
            return
    elif message.reply_to_message:
        target_id = message.reply_to_message.from_user.id
        target_username = message.reply_to_message.from_user.username or str(message.reply_to_message.from_user.id)
    else:
        await message.answer("Oh probably you mean /shisai, sir.\nUsage:\nAnswer to target user message and type /shisai.\nType /shisai @username")
        return
    chat_id = message.chat.id
    

    await safe_user(target_username, target_id, chat_id, ban_links=0, is_banned=True)
    depart_msg = await message.answer(f"侍 Dear, @{target_username}\nThy presence dishonors the GROUP. DEPART!!!")
    await asyncio.sleep(5)
    await message.chat.ban(user_id=target_id)
    await depart_msg.delete()


@router.message(Command("hirakiri"))
async def hirakiri(message: Message):
    sender = await message.chat.get_member(message.from_user.id)
    if sender.status not in ("administrator", "creator"):
        return

    leave = await message.answer("侍 Death poems\nare mere illusion\nDeath is death.\n- Warrior Takeo")
    await asyncio.sleep(5)
    try:
        await leave.delete()
    except Exception:
        pass
    await message.chat.bot.leave_chat(message.chat.id)

@router.message(Command("pardon"))
async def pardon(message: Message, command: CommandObject):
    sender = await message.chat.get_member(message.from_user.id)
    if sender.status not in ("administrator", "creator"):
        return
    
    if not command.args:
        await message.answer("Oh... I don't really understand your statement...\nProbably you mean /pardon @username?")
        return

    raw_args = command.args.split()
    username = raw_args[0].lstrip("@")
    user_id = await get_id_by_username(username)

    if not user_id:
        await message.answer("侍 No traitor detected")
        return

    await message.chat.unban(user_id=user_id, only_if_banned=True)
    await message.answer("The Sovereign hath pardoned the peasant!!")