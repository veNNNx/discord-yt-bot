import asyncio
import ctypes.util
from logging.config import dictConfig

from discord import Intents, opus

from config import DISCORD_BOT_TOKEN
from src.bot import DiscordBot
from src.modules.utils import LOGGING_CONFIG


async def main():
    dictConfig(LOGGING_CONFIG)

    if not opus.is_loaded():
        opus_library = ctypes.util.find_library("opus")
        if opus_library is None:
            raise RuntimeError("Error not found lib `libopus`")
        opus.load_opus(opus_library)

    intents = Intents.all()
    discord_bot = DiscordBot(command_prefix="!", intents=intents)
    await discord_bot._setup_cogs()
    await discord_bot.start(DISCORD_BOT_TOKEN)


if __name__ == "__main__":
    asyncio.run(main())
