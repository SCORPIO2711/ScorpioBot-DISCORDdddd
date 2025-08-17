# cogs/welcome_config.py
import discord
from discord import app_commands
from discord.ext import commands

WELCOME_CH_KEY   = "welcome_channel_id"
LEAVE_CH_KEY     = "leave_channel_id"
WELCOME_MSG_KEY  = "welcome_message"
LEAVE_MSG_KEY    = "leave_message"
WELCOME_IMG_KEY  = "welcome_image_url"

WELCOME_USE_EMBED = "welcome_use_embed"
EMBED_TITLE_KEY   = "welcome_embed_title"
EMBED_COLOR_KEY   = "welcome_embed_color"
EMBED_FOOTER_KEY  = "welcome_embed_footer"
EMBED_THUMB_KEY   = "welcome_embed_thumb"
EMBED_IMAGE_KEY   = "welcome_embed_image"

# NEW — départ
LEAVE_USE_EMBED = "leave_use_embed"
LEAVE_TITLE_KEY = "leave_embed_title"
LEAVE_COLOR_KEY = "leave_embed_color"
LEAVE_FOOTER_KEY = "leave_embed_footer"
LEAVE_THUMB_KEY = "leave_embed_thumb"
LEAVE_IMAGE_KEY = "leave_embed_image"

def is_admin():
    async def predicate(inter: discord.Interaction):
        return inter.user.guild_permissions.administrator
    return app_commands.check(predicate)

class WelcomeConfig(commands.GroupCog, name="welcome"):
    """Configuration du module Bienvenue / Départ + mode Embed"""
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    # ---------- Salons ----------
    @app_commands.command(name="setchannel", description="Salon des messages d'arrivée")
    @is_admin()
    async def setchannel(self, inter: discord.Interaction, channel: discord.TextChannel):
        self.bot.db.set(inter.guild_id, WELCOME_CH_KEY, str(channel.id))
        await inter.response.send_message(f"✅ Salon de bienvenue → {channel.mention}", ephemeral=True)

    @app_commands.command(name="setleave", description="Salon des messages de départ")
    @is_admin()
    async def setleave(self, inter: discord.Interaction, channel: discord.TextChannel):
        self.bot.db.set(inter.guild_id, LEAVE_CH_KEY, str(channel.id))
        await inter.response.send_message(f"✅ Salon de départ → {channel.mention}", ephemeral=True)

    # ---------- Texte ----------
    @app_commands.command(name="setmessage", description="Texte du message d'arrivée")
    @is_admin()
    async def setmessage(self, inter: discord.Interaction, *, message: str):
        self.bot.db.set(inter.guild_id, WELCOME_MSG_KEY, message)
        await inter.response.send_message("✅ Message d'arrivée enregistré.", ephemeral=True)

    @app_commands.command(name="setleave_message", description="Texte du message de départ")
    @is_admin()
    async def setleave_message(self, inter: discord.Interaction, *, message: str):
        self.bot.db.set(inter.guild_id, LEAVE_MSG_KEY, message)
        await inter.response.send_message("✅ Message de départ enregistré.", ephemeral=True)

    @app_commands.command(name="setimage", description="(Texte) grande image arrivée (URL)")
    @is_admin()
    async def setimage(self, inter: discord.Interaction, image_url: str):
        self.bot.db.set(inter.guild_id, WELCOME_IMG_KEY, image_url)
        await inter.response.send_message("🖼️ Image (mode texte) enregistrée.", ephemeral=True)

    # ---------- Embed ARRIVÉE ----------
    @app_commands.command(name="useembed", description="Activer/Désactiver l'embed d'arrivée")
    @is_admin()
    async def useembed(self, inter: discord.Interaction, enable: bool):
        self.bot.db.set(inter.guild_id, WELCOME_USE_EMBED, "1" if enable else "0")
        await inter.response.send_message(f"✅ Embed arrivée : {'activé' if enable else 'désactivé'}", ephemeral=True)

    @app_commands.command(name="embed_title", description="Titre embed arrivée")
    @is_admin()
    async def embed_title(self, inter: discord.Interaction, *, title: str):
        self.bot.db.set(inter.guild_id, EMBED_TITLE_KEY, title)
        await inter.response.send_message("✅ Titre (arrivée) défini.", ephemeral=True)

    @app_commands.command(name="embed_color", description="Couleur hex embed arrivée (ex: #8B5CF6)")
    @is_admin()
    async def embed_color(self, inter: discord.Interaction, hex_color: str):
        self.bot.db.set(inter.guild_id, EMBED_COLOR_KEY, hex_color)
        await inter.response.send_message(f"✅ Couleur (arrivée) : `{hex_color}`", ephemeral=True)

    @app_commands.command(name="embed_footer", description="Footer embed arrivée")
    @is_admin()
    async def embed_footer(self, inter: discord.Interaction, *, footer: str):
        self.bot.db.set(inter.guild_id, EMBED_FOOTER_KEY, footer)
        await inter.response.send_message("✅ Footer (arrivée) défini.", ephemeral=True)

    @app_commands.command(name="embed_thumb", description="Thumbnail arrivée (URL ou {avatar})")
    @is_admin()
    async def embed_thumb(self, inter: discord.Interaction, thumb_url_or_avatar: str):
        self.bot.db.set(inter.guild_id, EMBED_THUMB_KEY, thumb_url_or_avatar)
        await inter.response.send_message("✅ Thumbnail (arrivée) défini.", ephemeral=True)

    @app_commands.command(name="embed_image", description="Grande image arrivée (URL)")
    @is_admin()
    async def embed_image(self, inter: discord.Interaction, image_url: str):
        self.bot.db.set(inter.guild_id, EMBED_IMAGE_KEY, image_url)
        await inter.response.send_message("✅ Image (arrivée) définie.", ephemeral=True)

    # ---------- Embed DÉPART (NOUVEAU) ----------
    @app_commands.command(name="useembed_leave", description="Activer/Désactiver l'embed de départ")
    @is_admin()
    async def useembed_leave(self, inter: discord.Interaction, enable: bool):
        self.bot.db.set(inter.guild_id, LEAVE_USE_EMBED, "1" if enable else "0")
        await inter.response.send_message(f"✅ Embed départ : {'activé' if enable else 'désactivé'}", ephemeral=True)

    @app_commands.command(name="embed_title_leave", description="Titre embed départ")
    @is_admin()
    async def embed_title_leave(self, inter: discord.Interaction, *, title: str):
        self.bot.db.set(inter.guild_id, LEAVE_TITLE_KEY, title)
        await inter.response.send_message("✅ Titre (départ) défini.", ephemeral=True)

    @app_commands.command(name="embed_color_leave", description="Couleur hex embed départ (ex: #ED4245)")
    @is_admin()
    async def embed_color_leave(self, inter: discord.Interaction, hex_color: str):
        self.bot.db.set(inter.guild_id, LEAVE_COLOR_KEY, hex_color)
        await inter.response.send_message(f"✅ Couleur (départ) : `{hex_color}`", ephemeral=True)

    @app_commands.command(name="embed_footer_leave", description="Footer embed départ")
    @is_admin()
    async def embed_footer_leave(self, inter: discord.Interaction, *, footer: str):
        self.bot.db.set(inter.guild_id, LEAVE_FOOTER_KEY, footer)
        await inter.response.send_message("✅ Footer (départ) défini.", ephemeral=True)

    @app_commands.command(name="embed_thumb_leave", description="Thumbnail départ (URL ou {avatar})")
    @is_admin()
    async def embed_thumb_leave(self, inter: discord.Interaction, thumb_url_or_avatar: str):
        self.bot.db.set(inter.guild_id, LEAVE_THUMB_KEY, thumb_url_or_avatar)
        await inter.response.send_message("✅ Thumbnail (départ) défini.", ephemeral=True)

    @app_commands.command(name="embed_image_leave", description="Grande image départ (URL)")
    @is_admin()
    async def embed_image_leave(self, inter: discord.Interaction, image_url: str):
        self.bot.db.set(inter.guild_id, LEAVE_IMAGE_KEY, image_url)
        await inter.response.send_message("✅ Image (départ) définie.", ephemeral=True)

    # ---------- Aperçus ----------
    @app_commands.command(name="preview", description="Aperçu du message d'arrivée")
    @is_admin()
    async def preview(self, inter: discord.Interaction):
        member = inter.guild.get_member(inter.user.id) or await inter.guild.fetch_member(inter.user.id)
        from .welcome import build_welcome_embed, fmt, DEFAULT_WELCOME, WELCOME_MSG_KEY, WELCOME_USE_EMBED
        use_embed = (self.bot.db.get(inter.guild_id, WELCOME_USE_EMBED) == "1")
        if use_embed:
            await inter.response.send_message(embed=build_welcome_embed(self.bot, inter.guild_id, member), ephemeral=True)
        else:
            await inter.response.send_message(fmt(member, self.bot.db.get(inter.guild_id, WELCOME_MSG_KEY) or DEFAULT_WELCOME), ephemeral=True)

    @app_commands.command(name="preview_leave", description="Aperçu du message de départ")
    @is_admin()
    async def preview_leave(self, inter: discord.Interaction):
        member = inter.guild.get_member(inter.user.id) or await inter.guild.fetch_member(inter.user.id)
        from .welcome import build_leave_embed, fmt, DEFAULT_LEAVE, LEAVE_MSG_KEY, LEAVE_USE_EMBED
        use_embed = (self.bot.db.get(inter.guild_id, LEAVE_USE_EMBED) == "1")
        if use_embed:
            await inter.response.send_message(embed=build_leave_embed(self.bot, inter.guild_id, member), ephemeral=True)
        else:
            await inter.response.send_message(fmt(member, self.bot.db.get(inter.guild_id, LEAVE_MSG_KEY) or DEFAULT_LEAVE), ephemeral=True)

async def setup(bot: commands.Bot):
    await bot.add_cog(WelcomeConfig(bot))
