from discord.ext import commands
import random


class Fun(commands.Cog):

    def __init__(self, bot):
        self.bot = bot


    @commands.command()
    async def vibe(self, ctx):

        frases = [

            "vibe do servidor: suspeita",
            "energia: caótica",
            "tudo normal (não está)"

        ]

        await ctx.send(
            random.choice(frases)
        )



async def setup(bot):

    await bot.add_cog(
        Fun(bot)
    )