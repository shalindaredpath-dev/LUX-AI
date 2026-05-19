from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery

from bot.keyboards.menus import glossary_menu_keyboard, back_to_menu_keyboard
from bot.content import GLOSSARY

router = Router()


@router.message(Command("glossary"))
async def cmd_glossary(message: Message):
    """Команда /glossary — словарь терминов."""
    await message.answer(
        "📖 <b>Словарь терминов</b>\n\nВыберите раздел:",
        reply_markup=glossary_menu_keyboard(),
        parse_mode="HTML",
    )


@router.callback_query(F.data == "glossary")
async def show_glossary_menu(callback: CallbackQuery):
    """Показать меню словаря."""
    await callback.message.edit_text(
        "📖 <b>Словарь терминов</b>\n\nВыберите раздел:",
        reply_markup=glossary_menu_keyboard(),
        parse_mode="HTML",
    )
    await callback.answer()


@router.callback_query(F.data.startswith("gloss_"))
async def show_glossary_section(callback: CallbackQuery):
    """Показать раздел словаря."""
    section_key = callback.data
    section = GLOSSARY.get(section_key)

    if section:
        text = f"<b>{section['title']}</b>\n\n{section['text']}"
        await callback.message.edit_text(
            text,
            reply_markup=back_to_menu_keyboard(),
            parse_mode="HTML",
        )
    else:
        await callback.message.edit_text(
            "⚠️ Раздел не найден.",
            reply_markup=back_to_menu_keyboard(),
            parse_mode="HTML",
        )
    await callback.answer()
