# telegram-kid-explainer-bot

Локальний Telegram-бот, який приймає тему від користувача і повертає коротке пояснення простими словами “як 12-річному”.

Важливо: “система пояснення” **замокана в коді** і завжди повертає один і той самий текст.

## Вимоги

- Python 3.10+ (рекомендовано 3.11+)
- Telegram Bot Token від `@BotFather`

## Швидкий старт (Windows PowerShell)

```bash
cd telegram-kid-explainer-bot
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Задати токен (1 з варіантів):

1) Через змінну середовища на час поточної сесії PowerShell:

```bash
$env:TELEGRAM_BOT_TOKEN="PASTE_YOUR_TOKEN_HERE"
```

2) Або через файл `.env` у корені проєкту:

```env
TELEGRAM_BOT_TOKEN=PASTE_YOUR_TOKEN_HERE
```

Запуск:

```bash
python -m src.main
```

## Manual smoke-test

- В Telegram відкрий бота і надішли `/start` — має прийти коротка інструкція.
- Надішли будь-яку тему (наприклад, `Фотосинтез`, `Чорні діри`) — має прийти **однакова замокана** відповідь.
- Надішли порожнє повідомлення/пробіли — бот попросить надіслати тему.
