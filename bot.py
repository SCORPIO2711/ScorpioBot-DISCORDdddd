import os
from core.config_store import ConfigStore
import discord
from discord.ext import commands
from config import TOKEN
import asyncio
import json

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="!", intents=intents)

os.makedirs("data", exist_ok=True)
bot.db = ConfigStore("data/scorpio.db")  # accessible partout: self.bot.db

# Charger les modules activés depuis modules_config.json
with open("modules_config.json", "r") as f:
    module_settings = json.load(f)

cogs = [f"cogs.{name}" for name, enabled in module_settings.items() if enabled]

async def load_cogs():
    for cog in cogs:
        try:
            await bot.load_extension(cog)
        except Exception as e:
            print(f"Erreur en chargeant {cog} : {e}")

@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"{bot.user} est connecté et les commandes sont synchronisées !")

async def main():
    async with bot:
        await load_cogs()
        await bot.start(TOKEN)

asyncio.run(main())
