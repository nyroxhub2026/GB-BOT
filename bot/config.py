import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("DISCORD_TOKEN", "")
BOT_PREFIX = os.getenv("BOT_PREFIX", "!")
DATABASE_PATH = os.getenv("DATABASE_PATH", "gb_bot.db")

BOT_NAME = "GB-BOT"
BOT_LANGUAGE = "Հայերեն"

if not BOT_TOKEN:
  raise RuntimeError(
    "DISCORD_TOKEN-ը սահմանված չէ։"
    "Ավելացրու այն Environment Variables բաժնում։"
  )
