# Discord → Zapier Bot

Listens to messages in a Discord forum channel's threads and forwards them to a Zapier webhook.

## Setup

### 1. Discord Developer Portal
- Go to https://discord.com/developers/applications
- Select your app → **Bot** tab
- Under **Privileged Gateway Intents**, enable **Message Content Intent**
- Copy your bot token

### 2. Environment Variables

Set these in your deployment platform — never commit them to GitHub:

| Variable | Description |
|---|---|
| `DISCORD_BOT_TOKEN` | Your Discord bot token |
| `ZAPIER_WEBHOOK_URL` | Your Zapier catch webhook URL |
| `DISCORD_CHANNEL_ID` | Forum channel ID to watch (optional) |

---

## Deploy to Fly.io (free, no card required)

### Install flyctl
```bash
curl -L https://fly.io/install.sh | sh
```

### Sign up & deploy
```bash
fly auth signup        # or: fly auth login
fly launch             # choose a name, pick region (iad = US East is fine), say NO to Postgres/Redis
fly secrets set DISCORD_BOT_TOKEN=your-token-here ZAPIER_WEBHOOK_URL=your-webhook-here
fly deploy
```

That's it. Check logs with:
```bash
fly logs
```

---

## Deploy to Railway

1. Push this repo to GitHub
2. Go to https://railway.app → New Project → Deploy from GitHub
3. Select your repo
4. Add the environment variables in the Railway dashboard
5. Railway auto-detects the `Procfile` and runs `python bot.py`

---

## Deploy to Heroku

```bash
heroku create
heroku config:set DISCORD_BOT_TOKEN=... ZAPIER_WEBHOOK_URL=...
git push heroku main
heroku ps:scale worker=1
```

---

## What it sends to Zapier

When a user posts in a thread under your forum channel:

```json
{
  "content": "the message text",
  "author_username": "username",
  "author_id": "123456789",
  "channel_id": "forum channel id",
  "post_id": "thread id",
  "message_id": "message id"
}
```
