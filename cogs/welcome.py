# cogs/welcome.py
import discord
from discord.ext import commands
from datetime import datetime

# --- Clés communes ---
WELCOME_CH_KEY    = "welcome_channel_id"
LEAVE_CH_KEY      = "leave_channel_id"

WELCOME_MSG_KEY   = "welcome_message"
LEAVE_MSG_KEY     = "leave_message"
WELCOME_IMG_KEY   = "welcome_image_url"   # mode texte uniquement

# --- Embeds ARRIVÉE ---
WELCOME_USE_EMBED = "welcome_use_embed"   # "1"/"0"
EMBED_TITLE_KEY   = "welcome_embed_title"
EMBED_COLOR_KEY   = "welcome_embed_color"
EMBED_FOOTER_KEY  = "welcome_embed_footer"
EMBED_THUMB_KEY   = "welcome_embed_thumb"   # URL ou {avatar}
EMBED_IMAGE_KEY   = "welcome_embed_image"   # grande image

# --- Embeds DÉPART (nouveau) ---
LEAVE_USE_EMBED   = "leave_use_embed"      # "1"/"0"
LEAVE_TITLE_KEY   = "leave_embed_title"
LEAVE_COLOR_KEY   = "leave_embed_color"
LEAVE_FOOTER_KEY  = "leave_embed_footer"
LEAVE_THUMB_KEY   = "leave_embed_thumb"    # URL ou {avatar}
LEAVE_IMAGE_KEY   = "leave_embed_image"    # grande image

DEFAULT_WELCOME = (
    "🎉 Bienvenue {mention} sur **{server}** !\n"
    "Tu es notre **#{count}ᵉ** membre 🤝"
)
DEFAULT_LEAVE   = "👋 {name} a quitté **{server}**."

def fmt(member: discord.Member, template: str) -> str:
    g = member.guild
    created = member.created_at or datetime.utcnow()
    return template.format(
        user=str(member),
        name=member.name,
        mention=member.mention,
        id=member.id,
        server=g.name,
        server_id=g.id,
        count=g.member_count,
        created_at=created.strftime("%Y-%m-%d"),
    )

def parse_color(hex_str: str | None, fallback: int = 0x5865F2) -> discord.Color:
    if not hex_str:
        return discord.Color(fallback)
    s = hex_str.strip().lstrip("#")
    try:
        return discord.Color(int(s, 16))
    except Exception:
        return discord.Color(fallback)

def build_welcome_embed(bot: commands.Bot, gid: int, member: discord.Member) -> discord.Embed:
    title  = bot.db.get(gid, EMBED_TITLE_KEY)  or "Bienvenue !"
    color  = parse_color(bot.db.get(gid, EMBED_COLOR_KEY))
    footer = bot.db.get(gid, EMBED_FOOTER_KEY)
    thumb  = bot.db.get(gid, EMBED_THUMB_KEY)
    image  = bot.db.get(gid, EMBED_IMAGE_KEY)
    desc_t = bot.db.get(gid, WELCOME_MSG_KEY) or DEFAULT_WELCOME
    desc   = fmt(member, desc_t)

    em = discord.Embed(title=title, description=desc, color=color)
    if footer:
        em.set_footer(text=footer)
    if thumb == "{avatar}":
        em.set_thumbnail(url=member.display_avatar.url)
    elif thumb:
        em.set_thumbnail(url=thumb)
    if image:
        em.set_image(url=image)
    return em

# NEW: embed de départ
def build_leave_embed(bot: commands.Bot, gid: int, member: discord.Member) -> discord.Embed:
    title  = bot.db.get(gid, LEAVE_TITLE_KEY)  or "À bientôt…"
    color  = parse_color(bot.db.get(gid, LEAVE_COLOR_KEY), fallback=0xED4245)  # rouge par défaut
    footer = bot.db.get(gid, LEAVE_FOOTER_KEY)
    thumb  = bot.db.get(gid, LEAVE_THUMB_KEY)
    image  = bot.db.get(gid, LEAVE_IMAGE_KEY)
    desc_t = bot.db.get(gid, LEAVE_MSG_KEY) or DEFAULT_LEAVE
    desc   = fmt(member, desc_t)

    em = discord.Embed(title=title, description=desc, color=color)
    if footer:
        em.set_footer(text=footer)
    if thumb == "{avatar}":
        em.set_thumbnail(url=member.display_avatar.url)
    elif thumb:
        em.set_thumbnail(url=thumb)
    if image:
        em.set_image(url=image)
    return em

class Welcome(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_member_join(self, member: discord.Member):
        gid = member.guild.id
        ch_id = self.bot.db.get(gid, WELCOME_CH_KEY)
        if not ch_id: 
            return
        channel = member.guild.get_channel(int(ch_id))
        if not channel:
            return

        use_embed = (self.bot.db.get(gid, WELCOME_USE_EMBED) == "1")
        if use_embed:
            await channel.send(embed=build_welcome_embed(self.bot, gid, member))
        else:
            msg = self.bot.db.get(gid, WELCOME_MSG_KEY) or DEFAULT_WELCOME
            text = fmt(member, msg)
            img = self.bot.db.get(gid, WELCOME_IMG_KEY)
            if img:
                em = discord.Embed(description=text, color=discord.Color.green())
                em.set_image(url=img)
                await channel.send(embed=em)
            else:
                await channel.send(text)

    @commands.Cog.listener()
    async def on_member_remove(self, member: discord.Member):
        gid = member.guild.id
        ch_id = self.bot.db.get(gid, LEAVE_CH_KEY) or self.bot.db.get(gid, WELCOME_CH_KEY)
        if not ch_id:
            return
        channel = member.guild.get_channel(int(ch_id))
        if not channel:
            return

        use_embed = (self.bot.db.get(gid, LEAVE_USE_EMBED) == "1")
        if use_embed:
            await channel.send(embed=build_leave_embed(self.bot, gid, member))
        else:
            msg = self.bot.db.get(gid, LEAVE_MSG_KEY) or DEFAULT_LEAVE
            await channel.send(fmt(member, msg))

async def setup(bot: commands.Bot):
    await bot.add_cog(Welcome(bot))
