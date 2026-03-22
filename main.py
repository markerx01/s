import discord
from discord.ext import commands
 
intents = discord.Intents.default()
intents.voice_messages = True
 
bot = commands.Bot(command_prefix="!", intents=intents)
 
@bot.event
async def on_voice_state_update(member, before, after):
    if before.channel is None and after.channel is not None:
        await member.create_dm()
        await member.dm_channel.send(f"Welcome to the voice channel, {member.name}!")
    elif before.channel is not None and after.channel is None:
        await member.create_dm()
        await member.dm_channel.send(f"Goodbye, {member.name}!")
 
bot.run("YOUR_BOT_TOKEN")
