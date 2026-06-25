# 🏨 Travel Helper Bot

> **[English](#english) | [Русский](#русский)**

---

## English

A Telegram bot for travellers with tips from a real guest relations specialist. Get weather forecasts, find places to visit, and check currency exchange rates — all without leaving Telegram.

### Features

- `/start` — welcome message with all available commands
- `/checklist` — packing and travel checklist
- `/tips` — hotel check-in tips from a guest relations professional
- `/questions` — what to ask the hotel before booking
- `/rights` — your rights as a hotel guest
- `/weather <city>` — current weather in any city
- `/places <city>` — places to visit and things to do
- `/currency <code>` — exchange rate to Russian ruble (USD, EUR, TRY, EGP, and more)

### Screenshot

![Bot in action](screenshot.png)

### Tech Stack

| Tool | Purpose |
|---|---|
| Python 3.10+ | Core language |
| telegram | Low-level Telegram API types |
| python-telegram-bot | Telegram Bot API wrapper |
| requests | HTTP requests to external APIs |
| wttr.in API | Weather data |
| exchangerate.fun API | Currency exchange rates |

### Installation

```bash
git clone https://github.com/Tati-And/travel-helper-bot.git
cd travel-helper-bot
pip install -r requirements.txt
```

Add your Telegram bot token to `bot.py`:

```python
TOKEN = "your_token_here"
```

Then run:

```bash
python bot.py
```

### How to get a token

1. Open Telegram and find **@BotFather**
2. Send `/newbot` and follow the instructions
3. Copy the token and paste it into `bot.py`

---

## Русский

Телеграм-бот для путешественников с советами от настоящего специалиста по работе с гостями. Узнай погоду, найди достопримечательности и проверь курс валют — не выходя из Telegram.

### Возможности

- `/start` — приветствие со списком всех команд
- `/checklist` — чек-лист для сборов и поездки
- `/tips` — советы при заселении от специалиста guest relations
- `/questions` — что спросить у отеля перед бронированием
- `/rights` — права гостя в отеле
- `/weather <город>` — погода в любом городе
- `/places <город>` — достопримечательности и интересные места
- `/currency <код>` — курс валюты к рублю (USD, EUR, TRY, EGP и другие)

### Скриншот

![Бот в действии](screenshot.png)

### Стек технологий

| Инструмент | Назначение |
|---|---|
| Python 3.10+ | Основной язык |
| telegram | Низкоуровневые типы Telegram API |
| python-telegram-bot | Обёртка для Telegram Bot API |
| requests | HTTP-запросы к внешним API |
| wttr.in API | Данные о погоде |
| exchangerate.fun API | Курсы валют |

### Установка

```bash
git clone https://github.com/Tati-And/travel-helper-bot.git
cd travel-helper-bot
pip install -r requirements.txt
```

Добавь токен своего бота в `bot.py`:

```python
TOKEN = "your_token_here"
```

Затем запусти:

```bash
python bot.py
```

### Как получить токен

1. Открой Telegram и найди **@BotFather**
2. Отправь `/newbot` и следуй инструкциям
3. Скопируй токен и вставь его в `bot.py`

---

*Content written by a hospitality professional with 2+ years of guest relations experience.*
