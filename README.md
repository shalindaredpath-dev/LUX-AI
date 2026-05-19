# 🤖 LUX AI Bot — Telegram-бот для освоения нейросетей

Образовательный Telegram-бот, который помогает людям разобраться в мире нейросетей — просто, понятно и интерактивно.

## ✨ Возможности

| Функция | Описание |
|---------|----------|
| 📚 **Уроки** | 6 структурированных уроков: от основ до бизнес-применения |
| 📖 **Словарь** | Глоссарий терминов AI/ML (A–Z) |
| 🧠 **Квиз** | Интерактивный тест из 8 вопросов с отслеживанием результата |
| 💡 **Советы** | 8 практических советов для новичков |
| ❓ **FAQ** | Ответы на частые вопросы о нейросетях |

## 📋 Содержание уроков

1. Что такое нейросеть?
2. Типы нейросетей (MLP, CNN, RNN, Transformer, GAN)
3. Как обучаются нейросети
4. Практика: ChatGPT и аналоги
5. Генерация изображений (Midjourney, DALL-E, Stable Diffusion)
6. Нейросети для бизнеса

## 🛠 Технологии

- **Python 3.10+**
- **aiogram 3.4** — современный асинхронный фреймворк для Telegram Bot API
- **python-dotenv** — управление переменными окружения
- **FSM (Finite State Machine)** — для управления состояниями квиза

## 🚀 Установка и запуск

### 1. Клонируйте репозиторий

```bash
git clone https://github.com/shalindaredpath-dev/LUX-AI.git
cd LUX-AI
```

### 2. Создайте виртуальное окружение

```bash
python -m venv venv
source venv/bin/activate  # Linux/macOS
# или
venv\Scripts\activate     # Windows
```

### 3. Установите зависимости

```bash
pip install -r requirements.txt
```

### 4. Настройте переменные окружения

```bash
cp .env.example .env
```

Откройте файл `.env` и вставьте токен вашего бота:

```
BOT_TOKEN=123456789:ABCdefGHIjklMNOpqrSTUvwxYZ
```

> 💡 Токен можно получить у [@BotFather](https://t.me/BotFather) в Telegram.

### 5. Запустите бота

```bash
python run.py
```

Или:

```bash
python -m bot.main
```

## 📁 Структура проекта

```
LUX-AI/
├── bot/
│   ├── __init__.py
│   ├── main.py              # Точка входа, настройка диспетчера
│   ├── config.py            # Загрузка конфигурации из .env
│   ├── content.py           # Контент: уроки, словарь, квиз, советы, FAQ
│   ├── handlers/
│   │   ├── __init__.py
│   │   ├── start.py         # /start, /help, /tips, /faq, навигация
│   │   ├── lessons.py       # /lessons, выбор и показ уроков
│   │   ├── glossary.py      # /glossary, разделы словаря
│   │   └── quiz.py          # /quiz, FSM-квиз с подсчётом баллов
│   └── keyboards/
│       ├── __init__.py
│       └── menus.py         # Inline-клавиатуры
├── run.py                   # Скрипт запуска
├── requirements.txt         # Зависимости
├── .env.example             # Шаблон переменных окружения
├── .gitignore
└── README.md
```

## 🤝 Команды бота

| Команда | Действие |
|---------|----------|
| `/start` | Главное меню |
| `/help` | Справка по командам |
| `/lessons` | Список уроков |
| `/glossary` | Словарь терминов |
| `/quiz` | Начать тест |
| `/tips` | Советы новичкам |
| `/faq` | Частые вопросы |

## 📝 Лицензия

MIT License

## 👤 Автор

Создано с помощью [Kiro](https://kiro.dev)
