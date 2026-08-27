import discord
from discord.ext import commands
import os

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Bot connected as {bot.user}")

@bot.command()
@commands.has_permissions(administrator=True)
async def create(ctx, amount: int = 100):
    if amount > 100:
        await ctx.send("המקסימום הוא 100 חדרים.")
        return

    for i in range(amount):
        await ctx.guild.create_text_channel(f"חדר-{i+1}")

    await ctx.send(f"נוצרו {amount} חדרים!")

bot.run(os.environ["DISCORD_TOKEN"])
