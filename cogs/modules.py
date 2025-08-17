
import discord
from discord import app_commands
from discord.ext import commands
import json
import os

CONFIG_FILE = "modules_config.json"

class Modules(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="modules", description="Afficher et gérer les modules activés")
    async def modules(self, interaction: discord.Interaction):
        with open(CONFIG_FILE, "r") as f:
            config = json.load(f)

        embed = discord.Embed(
            title="🧩 Modules de ScorpioBot",
            description="Active ou désactive les modules via les boutons ci-dessous.",
            color=discord.Color.blurple()
        )

        for module, active in config.items():
            status = "🟢 Activé" if active else "🔴 Désactivé"
            embed.add_field(name=module, value=status, inline=True)

        view = ModuleToggleView(config)
        await interaction.response.send_message(embed=embed, view=view, ephemeral=True)

class ModuleToggleView(discord.ui.View):
    def __init__(self, config):
        super().__init__(timeout=60)
        self.config = config
        for module in config:
            self.add_item(ModuleToggleButton(module, config[module]))

class ModuleToggleButton(discord.ui.Button):
    def __init__(self, module_name, is_enabled):
        label = f"{'Désactiver' if is_enabled else 'Activer'}"
        style = discord.ButtonStyle.red if is_enabled else discord.ButtonStyle.green
        super().__init__(label=label, style=style, custom_id=module_name)
        self.module_name = module_name
        self.is_enabled = is_enabled

    async def callback(self, interaction: discord.Interaction):
        with open(CONFIG_FILE, "r") as f:
            config = json.load(f)

        config[self.module_name] = not self.is_enabled

        with open(CONFIG_FILE, "w") as f:
            json.dump(config, f, indent=4)

        await interaction.response.send_message(
            f"✅ Le module `{self.module_name}` est maintenant {'activé' if config[self.module_name] else 'désactivé'}. Redémarre le bot pour appliquer.",
            ephemeral=True
        )

async def setup(bot):
    await bot.add_cog(Modules(bot))
