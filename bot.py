import os
import discord
from discord.ext import commands
from discord import app_commands
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")
DATABASE_URL = os.getenv("DATABASE_URL")
GUILD_ID = int(os.getenv("GUILD_ID"))

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    guild = discord.Object(id=GUILD_ID)
    try:
        bot.tree.copy_global_to(guild=guild)
        await bot.tree.sync(guild=guild)
        print("keeper-bot is online as", bot.user)
    except Exception as e:
        print(f"Error syncing commands: {e}")

# Help command
@bot.tree.command(name="help_keeper", description="Show Lore & Seasonal Cycle commands")
async def help_keeper(interaction: discord.Interaction):
    embed = discord.Embed(title="📖 Keeper of Ages Commands", color=discord.Color.green())
    embed.add_field(name="Seasonal Lore", value="Posts lore snippets every season automatically.", inline=False)
    embed.add_field(name="Hall of Champions", value="Showcases winners of each season.", inline=False)
    embed.add_field(name="Exclusive Channels", value="Opens special channels when promoted.", inline=False)
    await interaction.response.send_message(embed=embed, ephemeral=True)

bot.run(TOKEN)
