# 🚀 Telegram Usernames Generator

## 🇷🇺 Генератор пятисимвольных юзернеймов для Telegram

Генератор подбирает пятисимвольные юзернеймы для Telegram и проверяет их доступность на Fragment. Когда находится свободный вариант, бот отправляет его вам в личные сообщения и при желании публикует в канале.

### ⚡ Как это работает

1. Генератор создаёт юзернейм из пяти символов, например `@n7ova`.
2. Проверяет его доступность на [Fragment](https://fragment.com/).
3. Если Fragment показывает, что юзернейм свободен, бот отправляет его вам в личные сообщения. Если публикация в канале включена, бот отправляет результат и туда.

### 🛠️ Быстрый старт

#### Установка зависимостей

Откройте папку проекта, создайте виртуальное окружение Python и активируйте его.

```bash
python -m venv .venv
source .venv/bin/activate
```

В Windows PowerShell для активации используйте следующую команду.

```powershell
.\.venv\Scripts\Activate.ps1
```

Если в репозитории есть файл зависимостей, используйте его. Библиотеки из описания проекта также можно установить напрямую.

```bash
python -m pip install aiogram requests fake-useragent
```

#### Настройка

Создайте бота через [BotFather](https://t.me/BotFather) и укажите следующие значения в настройках проекта.

| Переменная | Назначение |
| --- | --- |
| `BOT_TOKEN` | Токен бота, выданный BotFather. Не добавляйте его в коммиты и отчёты об ошибках. |
| `owner_id` | Числовой ID аккаунта Telegram, на который бот отправляет сообщения. |
| `channel_id` | Числовой ID канала. Укажите его, если включили публикацию в канале. ID должен начинаться с `-100`. |
| `proxy` | Необязательный прокси для HTTP-запросов в формате `http://user:pass@ip:port`. Для прямого подключения оставьте `None`. |

#### Запуск

Запустите скрипт из папки проекта.

```bash
python checker.py
```

Результаты появятся в чате с ботом. Если вы включили публикацию в канале, убедитесь, что бот может отправлять туда сообщения.

### 🤝 Помощь и участие в проекте

Вопросы по установке и сообщения об ошибках оставляйте во вкладке **Issues**, если она включена. Укажите версию Python, шаги для воспроизведения и текст ошибки. Инструкции по настройке ботов есть в [документации Telegram](https://core.telegram.org/bots).

Чтобы предложить изменение, откройте pull request и кратко опишите, что изменилось и как вы это проверили. Следуйте правилам участия, если они есть в репозитории.

<!-- Добавьте имена и ссылки на сопровождающих проекта. Если в репозитории есть LICENSE или CONTRIBUTING.md, укажите относительные ссылки на них. -->

---

## 🇺🇸 English

Generate five-character Telegram usernames, check their availability on Fragment, and get notified by a Telegram bot when a candidate is reported as available. You can also send the results to a Telegram channel.

### ⚡ How it works

1. The generator creates a five-character username candidate, such as `@n7ova`.
2. It checks the candidate on [Fragment](https://fragment.com/).
3. If Fragment reports the username as available, the bot sends it to your Telegram account and optionally posts it to your channel.

### 🛠️ Getting started

#### Install dependencies

From the project directory, create a Python virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows PowerShell, activate it with:

```powershell
.\.venv\Scripts\Activate.ps1
```

Use the repository’s dependency file if one is provided. To install the libraries listed for this project directly, run:

```bash
python -m pip install aiogram requests fake-useragent
```

#### Configure the generator

Create a bot with [BotFather](https://t.me/BotFather), then set these values in the project configuration.

| Variable | Purpose |
| --- | --- |
| `BOT_TOKEN` | Bot token issued by BotFather. Keep it out of commits and issue reports. |
| `owner_id` | Numeric ID of the Telegram account that receives the bot’s messages. |
| `channel_id` | Numeric ID of the destination channel. Set it if you enable channel posting. The ID must start with `-100`. |
| `proxy` | Optional proxy for HTTP requests, in the format `http://user:pass@ip:port`. Leave it as `None` to connect directly. |

#### Run the generator

Run the script from the project directory.

```bash
python checker.py
```

Check your chat with the bot for results. If you enabled channel posting, make sure the bot has permission to post in the destination channel.

### 🤝 Help and contributions

For setup questions and bug reports, use the repository’s Issues tab if it is enabled. Include your Python version, the steps to reproduce the issue, and any relevant error output. For questions about bot setup, see [Telegram’s bot documentation](https://core.telegram.org/bots).

To contribute, open a pull request with a short description of the change and how you tested it. Follow the repository’s contribution guide if one is provided.

<!-- Add maintainer names and links here when confirmed. If the repository has a LICENSE or CONTRIBUTING.md file, link to it using a relative path. -->
