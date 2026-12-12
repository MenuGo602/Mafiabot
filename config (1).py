import os

from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN", "")

MIN_PLAYERS = int(os.getenv("MIN_PLAYERS", "4"))
MAX_PLAYERS = int(os.getenv("MAX_PLAYERS", "15"))

NIGHT_SECONDS = int(os.getenv("NIGHT_SECONDS", "45"))
DAY_SECONDS = int(os.getenv("DAY_SECONDS", "90"))
VOTE_SECONDS = int(os.getenv("VOTE_SECONDS", "45"))
