from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command
from aiogram.utils.keyboard import InlineKeyboardBuilder

router = Router(name="config")

@router.message(Command("config"))
async def config(message: Message):
    keyboard = InlineKeyboardBuilder()

    keyboard.button(text="無 Anarchy", callback_data="config_anarchy")
    keyboard.button(text="和 Peaceful Censor", callback_data="config_peace")
    keyboard.button(text="厳 Martial Law", callback_data="config_martial")
    keyboard.button(text="Custom", callback_data="config_custom")

    keyboard.adjust(1)

    await message.answer("<b>Make a link law, Master!</b>\n\n"
                         "Please, choose censorship level:",
                         reply_markup=keyboard.as_markup(),
                         parse_mode="HTML")


@router.callback_query(F.data.startswith("config_"))
async def config_selected(callback: CallbackQuery):
    mode = callback.data.replace("config_", "")

    names = {
        "anarchy": "無 Anarchy",
        "peace": "和 Peaceful Censor",
        "martial": "厳 Martial Law",
        "custom": "Custom"
    }

    await callback.answer()
    if mode == "custom":
        await callback.message.edit_text(
            "<b>Custom Censor</b>\n\n"
            "Your majesty, please send me a *.txt file, containing your trigger links.\n\n"
            "For example:\n"
            "<code>somebadsite.com\n"
            "discord.gg\n"
            "casino</code>",
            parse_mode="HTML"
        )
        return
    await callback.message.edit_text(f"<b>{names[mode]}</b> has been selected!", parse_mode="HTML")


        
