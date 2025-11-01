import discord
from discord.ext import commands
import settings
import ssl
import certifi
import aiohttp
import asyncio


async def setup_client():
    print(f"[INFO] running GOGUMA-v.0.1.beta")
    # BOT SETUP
    intents = discord.Intents.default()
    intents.message_content = True  # NOQA

    # SSL 인증서 설정
    print(f'[INFO] CERTIFICATION DIR : {certifi.where()}')
    ssl_context = ssl.create_default_context(cafile=certifi.where())
    connector = aiohttp.TCPConnector(ssl=ssl_context)

    client = commands.Bot(command_prefix=".", intents=intents, connector=connector)

    @client.event
    async def on_ready() -> None:
        print(f'[INFO] {client.user} is now running')
        try:
            synced_commands = await client.tree.sync()
            print(f"[INFO] Synced {len(synced_commands)} commands.")
        except Exception as e:
            print("[ERROR] An error with syncing application commands has occured: ", e)

    return client


async def load_cog(client):
    for cog_file in settings.COGS_DIR.glob("*.py"):
        await client.load_extension(f"cogs.{cog_file.name[:-3]}")


async def main():
    client = await setup_client()
    async with client:
        await load_cog(client)
        await client.start(token=settings.TOKEN)

if __name__ == "__main__":
    asyncio.run(main())
