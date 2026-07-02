import discord
import requests
import os
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
from discord.ext import commands

BOT_TOKEN = os.environ["DISCORD_BOT_TOKEN"]
ZAPIER_WEBHOOK = os.environ["ZAPIER_WEBHOOK_URL"]
CHANNEL_ID = int(os.environ.get("DISCORD_CHANNEL_ID", "1521469619301253170"))
PORT = int(os.environ.get("PORT", "8080"))

# Simple health check server so Render keeps the process alive
class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"OK")

    def log_message(self, format, *args):
        pass  # silence request logs

def run_health_server():
    server = HTTPServer(("0.0.0.0", PORT), HealthHandler)
    server.serve_forever()

# Start health server in background thread
threading.Thread(target=run_health_server, daemon=True).start()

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
        return

    if not isinstance(message.channel, discord.Thread):
        return

    if message.channel.parent_id != CHANNEL_ID:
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
