import discord
import requests
import json
import os

def get_meme():
    resp = requests.get("https://nekos.best/api/v2/neko")
    data = resp.json()
    return data["results"][0]["url"]

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'We have logged in as {client.user}')

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.content.startswith('$meme'):
        await message.channel.send(get_meme())

token = os.getenv('DISCORD_TOKEN')
client.run(token)
