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
 
bot.run("https://discord.com/api/webhooks/1485269567789072466/xgY1uY7W3tX9h1X_4IdyS4ROcJ2Qx39ffM6xIONV9Y_ge8QToD_XqNfjYbBy0sFA276K")
