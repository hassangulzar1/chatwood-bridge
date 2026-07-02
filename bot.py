import discord
import requests
import os
from discord.ext import commands

BOT_TOKEN = os.environ["DISCORD_BOT_TOKEN"]
ZAPIER_WEBHOOK = os.environ["ZAPIER_WEBHOOK_URL"]
CHANNEL_ID = int(os.environ.get("DISCORD_CHANNEL_ID", "1521469619301253170"))

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Bot logged in as {bot.user}")
    print(f"Listening to channel: {CHANNEL_ID}")

@bot.event
async def on_message(message):
    if message.author.bot:
        print(f"Ignoring bot message from {message.author}")
        return

    if not isinstance(message.channel, discord.Thread):
        print(f"Skipping non-thread message in: {message.channel}")
        return

    if message.channel.parent_id != CHANNEL_ID:
        print(f"Message in wrong channel: {message.channel.parent_id}")
        return

    post_id = str(message.channel.id)

    payload = {
        "content": message.content,
        "author_username": message.author.name,
        "author_id": str(message.author.id),
        "channel_id": str(CHANNEL_ID),
        "post_id": post_id,
        "message_id": str(message.id)
    }

    print(f"Sending to Zapier: {payload}")

    try:
        response = requests.post(ZAPIER_WEBHOOK, json=payload)
        print(f"Sent to Zapier. Status: {response.status_code}")
    except Exception as e:
        print(f"Error sending to Zapier: {e}")

bot.run(BOT_TOKEN)
