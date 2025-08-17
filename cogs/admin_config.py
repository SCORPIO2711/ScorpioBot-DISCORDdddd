# cogs/admin_config.py
import discord
from discord import app_commands
from discord.ext import commands

def is_admin():
    async def predicate(interaction: discord.Interaction):
        return interaction.user.guild_permissions.administrator
    return app_commands.check(predicate)

class AdminConfig(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    # ---------- KV générique ----------
    @app_commands.command(name="cfg_get", description="Voir une valeur de config")
    @is_admin()
    async def cfg_get(self, interaction: discord.Interaction, key: str):
        val = self.bot.db.get(interaction.guild_id, key)
        await interaction.response.send_message(
            f"🔎 **{key}** = `{val}`" if val is not None else f"❌ **{key}** n'est pas défini.",
            ephemeral=True
        )

    @app_commands.command(name="cfg_set", description="Définir une valeur de config (texte/ID)")
    @is_admin()
    async def cfg_set(self, interaction: discord.Interaction, key: str, value: str):
        self.bot.db.set(interaction.guild_id, key, value)
        await interaction.response.send_message(f"✅ **{key}** enregistré : `{value}`", ephemeral=True)

    @app_commands.command(name="cfg_set_channel", description="Associer un salon à une clé")
    @is_admin()
    async def cfg_set_channel(self, interaction: discord.Interaction, key: str, channel: discord.TextChannel):
        self.bot.db.set(interaction.guild_id, key, str(channel.id))
        await interaction.response.send_message(f"✅ **{key}** → {channel.mention}", ephemeral=True)

    @app_commands.command(name="cfg_set_role", description="Associer un rôle à une clé")
    @is_admin()
    async def cfg_set_role(self, interaction: discord.Interaction, key: str, role: discord.Role):
        self.bot.db.set(interaction.guild_id, key, str(role.id))
        await interaction.response.send_message(f"✅ **{key}** → {role.mention}", ephemeral=True)

    # ---------- Modules on/off ----------
    @app_commands.command(name="module_toggle", description="Activer/Désactiver un module (enregistre en DB)")
    @is_admin()
    async def module_toggle(self, interaction: discord.Interaction, module: str, enabled: bool):
        self.bot.db.set_module(interaction.guild_id, module, enabled)
        await interaction.response.send_message(
            f"🧩 Module **{module}** → {'🟢 activé' if enabled else '🔴 désactivé'}",
            ephemeral=True
        )

    # ---------- Reload d'un cog (dev) ----------
    @app_commands.command(name="reload_module", description="Reload rapide d'un module (unload + load)")
    @is_admin()
    async def reload_module(self, interaction: discord.Interaction, module: str):
        ext = f"cogs.{module}"
        # on tente de décharger sans râler si déjà déchargé
        try:
            await self.bot.unload_extension(ext)
        except Exception:
            pass
        try:
            await self.bot.load_extension(ext)
            await interaction.response.send_message(f"✅ Reload `{ext}` ok.", ephemeral=True)
        except Exception as e:
            await interaction.response.send_message(f"❌ Reload `{ext}` échoué : `{e}`", ephemeral=True)

async def setup(bot: commands.Bot):
    await bot.add_cog(AdminConfig(bot))
