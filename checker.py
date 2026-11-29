import asyncio
import random
import re
import string
import requests
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from fake_useragent import UserAgent
from aiogram import Bot, types

ua = UserAgent()

BOT_TOKEN = "BOT_TOKEN_HERE"
owner_id = 1234456789
proxy = None
channel_id = -10012345678
words = [
    "found", "True", "true"
]

token = BOT_TOKEN
user_id = owner_id
bot = Bot(token=token, default=DefaultBotProperties(parse_mode=ParseMode.HTML))

async def send(username, status: bool = True):
    text_t = f"<tg-emoji emoji-id=\"5339112148175959615\">🟢</tg-emoji> @{username} <b>свободен</b>\n\n<code>{username}</code>"
    text_e = f"❌ Возникла ошибка: {username}"
    if status == True:
        await bot.send_message(
            chat_id=user_id,
            text=text_t
            )
        if channel_id:
            await send_channel(username, status)
    else:
        await bot.send_message(
            chat_id=user_id,
            text=text_e
        )

async def send_channel(username, status: bool = True):
    await bot.send_message(channel_id, f"@{username}")


def get_ua() -> str:
    return ua.random


def get_fragment_hash() -> tuple[requests.Session, str]:
    session = requests.Session()
    proxy_url = proxy
    if proxy_url:
        session.proxies = {"http": proxy_url, "https": proxy_url}

        session.headers.update({
            "User-Agent": get_ua(),
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.5",
            "Referer": "https://google.com",
            "DNT": "1",
        })

    response = session.get("https://fragment.com", timeout=10)
    response.raise_for_status()
    match = re.search(r'/api\?hash=([a-fA-F0-9]+)', response.text)
    if not match:
            raise ValueError("Не удалось найти api hash в ответе fragment.com")

    api_hash = match.group(1)
    return session, api_hash



def get_user(username: str):
    session, api_hash = get_fragment_hash()
    response = session.post(
        f"https://fragment.com/api?hash={api_hash}",
        data={
            "query": username,
            "method": "searchStarsRecipient"
        },
        headers={
            "X-Requested-With": "XMLHttpRequest",
            "Referer": "https://fragment.com",
        },
        timeout=10
    )
    response.raise_for_status()
    return response.json()


async def get_random_username():
    alphabet = string.ascii_lowercase + string.digits
    n = ['3', '4', '5', '6', "6"]
    c = 0
    username = random.choice(string.ascii_lowercase)
    username += ''.join(random.choices(alphabet, k=3))
    i = random.randint(1, 3)
    username = username[:i] + '_' + username[i:]
    return username

async def main():
    while True:
        user = await get_random_username()
        print(f" 🚀 Чекаю {user}...")
        response = get_user(
            username=str(user)
        )
        respone = str(response)
        if "true" in respone or "True" in respone or "assigned" in respone:
            print(f" ❌ {user} занят")
        else:
            print(f"✅ {user} свободен")
#           print(respone)
            await send(user, True)
#            print("Отправлено юзеру через бота")
        await asyncio.sleep(2)


asyncio.run(main())




