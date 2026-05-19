from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery

from bot.keyboards.menus import lessons_menu_keyboard, back_to_menu_keyboard
from bot.content import LESSONS

router = Router()


@router.message(Command("lessons"))
async def cmd_lessons(message: Message):
    """Команда /lessons — список уроков."""
    await message.answer(
        "📚 <b>Уроки по нейросетям</b>\n\nВыберите урок:",
        reply_markup=lessons_menu_keyboard(),
        parse_mode="HTML",
    )


@router.callback_query(F.data == "lessons")
async def show_lessons_menu(callback: CallbackQuery):
    """Показать меню уроков."""
    await callback.message.edit_text(
        "📚 <b>Уроки по нейросетям</b>\n\nВыберите урок:",
        reply_markup=lessons_menu_keyboard(),
        parse_mode="HTML",
    )
    await callback.answer()


@router.callback_query(F.data.startswith("lesson_"))
async def show_lesson(callback: CallbackQuery):
    """Показать конкретный урок."""
    lesson_key = callback.data
    lesson = LESSONS.get(lesson_key)

    if lesson:
        text = f"<b>{lesson['title']}</b>\n\n{lesson['text']}"
        await callback.message.edit_text(
            text,
            reply_markup=back_to_menu_keyboard(),
            parse_mode="HTML",
        )
    else:
        await callback.message.edit_text(
            "⚠️ Урок не найден.",
            reply_markup=back_to_menu_keyboard(),
            parse_mode="HTML",
        )
    await callback.answer()
