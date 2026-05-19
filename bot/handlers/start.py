from aiogram import Router, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery

from bot.keyboards.menus import main_menu_keyboard
from bot.content import TIPS, FAQ
from bot.keyboards.menus import back_to_menu_keyboard

router = Router()

WELCOME_TEXT = (
    "👋 <b>Привет! Я — LUX AI Bot</b>\n\n"
    "Я помогу тебе разобраться в мире нейросетей — просто и понятно.\n\n"
    "🔹 Изучай уроки по нейросетям\n"
    "🔹 Узнавай термины из словаря\n"
    "🔹 Проверяй знания в квизе\n"
    "🔹 Получай советы для новичков\n\n"
    "Выбери, с чего начать 👇"
)


@router.message(CommandStart())
async def cmd_start(message: Message):
    """Обработка команды /start."""
    await message.answer(
        WELCOME_TEXT,
        reply_markup=main_menu_keyboard(),
        parse_mode="HTML",
    )


@router.message(Command("help"))
async def cmd_help(message: Message):
    """Обработка команды /help."""
    help_text = (
        "🆘 <b>Помощь</b>\n\n"
        "Доступные команды:\n"
        "/start — Главное меню\n"
        "/help — Эта справка\n"
        "/lessons — Уроки по нейросетям\n"
        "/glossary — Словарь терминов\n"
        "/quiz — Тест знаний\n"
        "/tips — Советы новичкам\n"
        "/faq — Частые вопросы\n\n"
        "Или просто используй кнопки меню! 👇"
    )
    await message.answer(
        help_text,
        reply_markup=main_menu_keyboard(),
        parse_mode="HTML",
    )


@router.callback_query(F.data == "back_to_menu")
async def back_to_menu(callback: CallbackQuery):
    """Возврат в главное меню."""
    await callback.message.edit_text(
        WELCOME_TEXT,
        reply_markup=main_menu_keyboard(),
        parse_mode="HTML",
    )
    await callback.answer()


@router.callback_query(F.data == "tips")
async def show_tips(callback: CallbackQuery):
    """Показать советы новичкам."""
    await callback.message.edit_text(
        TIPS,
        reply_markup=back_to_menu_keyboard(),
        parse_mode="HTML",
    )
    await callback.answer()


@router.message(Command("tips"))
async def cmd_tips(message: Message):
    """Команда /tips."""
    await message.answer(
        TIPS,
        reply_markup=back_to_menu_keyboard(),
        parse_mode="HTML",
    )


@router.callback_query(F.data == "faq")
async def show_faq(callback: CallbackQuery):
    """Показать FAQ."""
    await callback.message.edit_text(
        FAQ,
        reply_markup=back_to_menu_keyboard(),
        parse_mode="HTML",
    )
    await callback.answer()


@router.message(Command("faq"))
async def cmd_faq(message: Message):
    """Команда /faq."""
    await message.answer(
        FAQ,
        reply_markup=back_to_menu_keyboard(),
        parse_mode="HTML",
    )
