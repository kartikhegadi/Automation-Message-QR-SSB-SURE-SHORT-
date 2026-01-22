import asyncio
from telegram import Bot

BOT_TOKEN = "7574166777:AAELrkkv_AxYvWzIO-V7dogMzbWV3DYCEzs"

async def main():
    bot = Bot(BOT_TOKEN)
    updates = await bot.get_updates()
    
    for update in updates:
        if update.message:
            print("Chat ID:", update.message.chat.id, "| Title:", update.message.chat.title)

asyncio.run(main())
