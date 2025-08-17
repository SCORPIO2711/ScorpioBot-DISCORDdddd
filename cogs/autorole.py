import discord
from discord.ext import commands

AUTOROLE_KEY = "autorole_id"

class Autorole(commands.Cog):
    def __init__(self, bot): self.bot = bot

    @commands.Cog.listener()
    async def on_member_join(self, member: discord.Member):
        gid = member.guild.id
        role_id = self.bot.db.get(gid, AUTOROLE_KEY)
        if not role_id: return
        role = member.guild.get_role(int(role_id))
        if role:
            try:
                await member.add_roles(role, reason="Autorole - ScorpioBot")
            except discord.Forbidden:
                # Rôle du bot trop bas
                pass

async def setup(bot): await bot.add_cog(Autorole(bot))
