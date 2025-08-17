# cogs/config_menu.py
import discord
from discord import app_commands
from discord.ext import commands

class ConfigMenu(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="config", description="Configurer un module du bot")
    async def config(self, interaction: discord.Interaction):
        view = ConfigView(self.bot)
        embed = discord.Embed(
            title="⚙️ Panneau de configuration",
            description="Choisis un module à configurer dans le menu ci-dessous.",
            color=discord.Color.blurple()
        )
        await interaction.response.send_message(embed=embed, view=view, ephemeral=True)


class ConfigView(discord.ui.View):
    def __init__(self, bot):
        super().__init__(timeout=60)
        self.add_item(ConfigSelect(bot))


class ConfigSelect(discord.ui.Select):
    def __init__(self, bot):
        self.bot = bot
        options = [
            discord.SelectOption(label="🎉 Bienvenue / Départ", value="welcome", description="Configurer les messages d'arrivée et départ"),
            discord.SelectOption(label="📝 Logs", value="logs", description="Configurer le système de logs"),
            discord.SelectOption(label="🧠 AutoRole", value="autorole", description="Configurer l’attribution automatique des rôles"),
            discord.SelectOption(label="🎫 Tickets", value="tickets", description="Configurer le module de tickets"),
            discord.SelectOption(label="🛡️ Modération", value="moderation", description="Configurer le module de modération"),
            discord.SelectOption(label="📢 Suggestions", value="suggestions", description="Configurer le système de suggestions"),
        ]
        super().__init__(placeholder="Sélectionne un module…", options=options, min_values=1, max_values=1)

    async def callback(self, interaction: discord.Interaction):
        module = self.values[0]

        if module == "welcome":
            await interaction.response.send_message(
                "🔧 Utilise les commandes `/welcome ...` pour configurer les messages de bienvenue/départ.\n"
                "👉 Par exemple : `/welcome setchannel`, `/welcome setleave_message`, `/welcome preview`",
                ephemeral=True
            )
        elif module == "logs":
            await interaction.response.send_message(
                "📜 Utilise les commandes `/logs ...` pour configurer le système de logs.",
                ephemeral=True
            )
        elif module == "autorole":
            await interaction.response.send_message(
                "🧠 Utilise les commandes `/autorole ...` pour configurer l’attribution automatique des rôles.",
                ephemeral=True
            )
        elif module == "tickets":
            await interaction.response.send_message(
                "🎫 Utilise les commandes `/tickets ...` pour configurer les tickets.",
                ephemeral=True
            )
        elif module == "moderation":
            await interaction.response.send_message(
                "🛡️ Utilise les commandes `/moderation ...` pour configurer la modération.",
                ephemeral=True
            )
        elif module == "suggestions":
            await interaction.response.send_message(
                "📢 Utilise les commandes `/suggestions ...` pour configurer les suggestions.",
                ephemeral=True
            )
        else:
            await interaction.response.send_message("❌ Module inconnu.", ephemeral=True)


async def setup(bot: commands.Bot):
    await bot.add_cog(ConfigMenu(bot))
