from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def main_menu_keyboard() -> InlineKeyboardMarkup:
    """Главное меню бота."""
    buttons = [
        [InlineKeyboardButton(text="📚 Уроки по нейросетям", callback_data="lessons")],
        [InlineKeyboardButton(text="📖 Словарь терминов", callback_data="glossary")],
        [InlineKeyboardButton(text="🧠 Тест знаний", callback_data="quiz")],
        [InlineKeyboardButton(text="💡 Советы новичкам", callback_data="tips")],
        [InlineKeyboardButton(text="❓ FAQ", callback_data="faq")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)


def lessons_menu_keyboard() -> InlineKeyboardMarkup:
    """Меню выбора урока."""
    buttons = [
        [InlineKeyboardButton(text="1️⃣ Что такое нейросеть?", callback_data="lesson_1")],
        [InlineKeyboardButton(text="2️⃣ Типы нейросетей", callback_data="lesson_2")],
        [InlineKeyboardButton(text="3️⃣ Как обучаются нейросети", callback_data="lesson_3")],
        [InlineKeyboardButton(text="4️⃣ Практика: ChatGPT и аналоги", callback_data="lesson_4")],
        [InlineKeyboardButton(text="5️⃣ Генерация изображений", callback_data="lesson_5")],
        [InlineKeyboardButton(text="6️⃣ Нейросети для бизнеса", callback_data="lesson_6")],
        [InlineKeyboardButton(text="🔙 Назад в меню", callback_data="back_to_menu")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)


def glossary_menu_keyboard() -> InlineKeyboardMarkup:
    """Меню словаря терминов."""
    buttons = [
        [InlineKeyboardButton(text="🔤 A–G", callback_data="gloss_ag")],
        [InlineKeyboardButton(text="🔤 H–N", callback_data="gloss_hn")],
        [InlineKeyboardButton(text="🔤 O–Z", callback_data="gloss_oz")],
        [InlineKeyboardButton(text="🔙 Назад в меню", callback_data="back_to_menu")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)


def quiz_answer_keyboard(correct: str, options: list[str]) -> InlineKeyboardMarkup:
    """Клавиатура с вариантами ответа для квиза."""
    buttons = [
        [InlineKeyboardButton(text=opt, callback_data=f"quiz_answer_{opt}")]
        for opt in options
    ]
    buttons.append([InlineKeyboardButton(text="⏭ Следующий вопрос", callback_data="quiz_next")])
    return InlineKeyboardMarkup(inline_keyboard=buttons)


def back_to_menu_keyboard() -> InlineKeyboardMarkup:
    """Кнопка возврата в главное меню."""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🔙 Назад в меню", callback_data="back_to_menu")]
        ]
    )
