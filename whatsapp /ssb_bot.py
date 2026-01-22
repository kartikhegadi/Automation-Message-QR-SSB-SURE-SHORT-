import pandas as pd
import asyncio
from telegram import Bot
from telegram.error import TelegramError

BOT_TOKEN = "7574166777:AAELrkkv_AxYvWzIO-V7dogMzbWV3DYCEzs"
CHAT_ID = -1003035056817
EXCEL_FILE = "ssb_messages.xlsx"

# Load Excel
df = pd.read_excel(EXCEL_FILE)
bot = Bot(BOT_TOKEN)

async def send_wat_srt():
    global df
    if df.empty:
        print("No more messages to send!")
        return

    wat = df.iloc[0]['WAT']
    srt = df.iloc[0]['SRT']

    try:
        await bot.send_message(chat_id=CHAT_ID, text=f"WAT: {wat}")
        await bot.send_message(chat_id=CHAT_ID, text="Congrats! WAT sent successfully 🎉")
        await bot.send_message(chat_id=CHAT_ID, text=f"SRT: {srt}")
        print(f"Sent WAT: {wat} | SRT: {srt}")

        # Remove first row and save Excel
        df = df.iloc[1:]
        df.to_excel(EXCEL_FILE, index=False)
        print("Excel updated for next message.")

    except TelegramError as e:
        print("Error sending message:", e)

async def scheduler():
    while True:
        await send_wat_srt()
        # Wait 1 hour before sending next message
        await asyncio.sleep(3600)

if __name__ == "__main__":
    print("Bot is running... Sending WAT & SRT every hour to your group.")
    asyncio.run(scheduler())
