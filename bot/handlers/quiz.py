import random

from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from bot.keyboards.menus import back_to_menu_keyboard
from bot.content import QUIZ_QUESTIONS

router = Router()


class QuizState(StatesGroup):
    """Состояния квиза."""
    active = State()


def get_random_question(exclude_indices: list[int] | None = None) -> tuple[int, dict] | None:
    """Получить случайный вопрос, исключая уже заданные."""
    if exclude_indices is None:
        exclude_indices = []

    available = [
        (i, q) for i, q in enumerate(QUIZ_QUESTIONS)
        if i not in exclude_indices
    ]

    if not available:
        return None

    return random.choice(available)


def make_quiz_keyboard(options: list[str]):
    """Создать клавиатуру с вариантами ответа."""
    from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

    buttons = [
        [InlineKeyboardButton(text=opt, callback_data=f"quiz_ans:{i}")]
        for i, opt in enumerate(options)
    ]
    buttons.append(
        [InlineKeyboardButton(text="🔙 Завершить квиз", callback_data="quiz_end")]
    )
    return InlineKeyboardMarkup(inline_keyboard=buttons)


@router.message(Command("quiz"))
async def cmd_quiz(message: Message, state: FSMContext):
    """Начать квиз."""
    await start_quiz(message, state, edit=False)


@router.callback_query(F.data == "quiz")
async def cb_quiz(callback: CallbackQuery, state: FSMContext):
    """Начать квиз из меню."""
    await start_quiz(callback.message, state, edit=True)
    await callback.answer()


async def start_quiz(message: Message, state: FSMContext, edit: bool = False):
    """Инициализация квиза."""
    result = get_random_question()
    if not result:
        text = "⚠️ Вопросов нет."
        if edit:
            await message.edit_text(text, reply_markup=back_to_menu_keyboard(), parse_mode="HTML")
        else:
            await message.answer(text, reply_markup=back_to_menu_keyboard(), parse_mode="HTML")
        return

    idx, question = result
    await state.set_state(QuizState.active)
    await state.update_data(
        asked=[idx],
        correct_count=0,
        total_count=0,
        current_idx=idx,
    )

    text = (
        f"🧠 <b>Тест знаний по нейросетям</b>\n\n"
        f"<b>Вопрос 1:</b>\n{question['question']}"
    )
    keyboard = make_quiz_keyboard(question["options"])

    if edit:
        await message.edit_text(text, reply_markup=keyboard, parse_mode="HTML")
    else:
        await message.answer(text, reply_markup=keyboard, parse_mode="HTML")


@router.callback_query(F.data.startswith("quiz_ans:"), QuizState.active)
async def handle_quiz_answer(callback: CallbackQuery, state: FSMContext):
    """Обработка ответа на вопрос квиза."""
    data = await state.get_data()
    current_idx = data["current_idx"]
    question = QUIZ_QUESTIONS[current_idx]

    answer_idx = int(callback.data.split(":")[1])
    selected = question["options"][answer_idx]
    correct = question["correct"]

    total = data["total_count"] + 1
    correct_count = data["correct_count"]

    if selected == correct:
        correct_count += 1
        result_text = "✅ Правильно!"
    else:
        result_text = f"❌ Неверно. Правильный ответ: <b>{correct}</b>"

    await state.update_data(correct_count=correct_count, total_count=total)

    # Следующий вопрос
    next_q = get_random_question(exclude_indices=data["asked"])

    if next_q:
        next_idx, next_question = next_q
        asked = data["asked"] + [next_idx]
        await state.update_data(asked=asked, current_idx=next_idx)

        text = (
            f"{result_text}\n\n"
            f"📊 Счёт: {correct_count}/{total}\n\n"
            f"<b>Вопрос {total + 1}:</b>\n{next_question['question']}"
        )
        keyboard = make_quiz_keyboard(next_question["options"])
    else:
        # Квиз окончен
        text = (
            f"{result_text}\n\n"
            f"🏁 <b>Квиз завершён!</b>\n\n"
            f"📊 Ваш результат: <b>{correct_count}/{total}</b>\n\n"
        )
        if correct_count == total:
            text += "🏆 Отличный результат! Вы настоящий эксперт!"
        elif correct_count >= total * 0.7:
            text += "👍 Хорошо! Вы неплохо разбираетесь в нейросетях!"
        elif correct_count >= total * 0.5:
            text += "📚 Неплохо, но стоит подучить материал. Пройдите уроки!"
        else:
            text += "💪 Не расстраивайтесь! Изучите уроки и попробуйте снова."

        keyboard = back_to_menu_keyboard()
        await state.clear()

    await callback.message.edit_text(text, reply_markup=keyboard, parse_mode="HTML")
    await callback.answer()


@router.callback_query(F.data == "quiz_end", QuizState.active)
async def end_quiz(callback: CallbackQuery, state: FSMContext):
    """Досрочное завершение квиза."""
    data = await state.get_data()
    correct_count = data.get("correct_count", 0)
    total = data.get("total_count", 0)

    text = (
        f"🏁 <b>Квиз завершён досрочно.</b>\n\n"
        f"📊 Ваш результат: <b>{correct_count}/{total}</b>"
    )

    await state.clear()
    await callback.message.edit_text(
        text, reply_markup=back_to_menu_keyboard(), parse_mode="HTML"
    )
    await callback.answer()


@router.callback_query(F.data == "quiz_next")
async def quiz_next_no_state(callback: CallbackQuery):
    """Если состояние потеряно."""
    await callback.message.edit_text(
        "⚠️ Квиз не активен. Начните заново.",
        reply_markup=back_to_menu_keyboard(),
        parse_mode="HTML",
    )
    await callback.answer()
