# discord.py bot

A small Discord bot in Python with a `/ping` slash command, ready to host for free on
[Silly Development](https://sillydev.co.uk).

[![Deploy to Silly Development](https://sillydev.co.uk/deploy/button.svg)](https://sillydev.co.uk/deploy?repository=https://github.com/baunehenry-ctrl/Duckling-Bot&runtime=python)

After you push this to your own GitHub repository, replace `YOUR-NAME/YOUR-REPO` in the link
above with it. The button then opens Silly Development with your repository filled in: pick a
server and confirm, and it is deployed.

## Run it on your computer

You need Python 3.9 or later and a bot token from the
[Discord developer portal](https://discord.com/developers/applications) (Bot, Reset Token).

```sh
python -m venv .venv
source .venv/bin/activate        # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env             # then put your token in .env
python main.py
```

Invite the bot with the OAuth2 URL generator in the developer portal (scopes `bot` and
`applications.commands`), then type `/ping` in your server.

## Run it on Silly Development

1. Push this folder to a GitHub repository of your own. `.env` is in `.gitignore`: keep your
   token out of Git.
2. Click the Deploy button above (with your repository in the link), or in the panel open your
   server's GitHub tab and link the repository.
3. In the server's Startup tab, set the main file to `main.py`. Set `DISCORD_TOKEN` in the
   server's settings in the panel (or upload a `.env` file next to `main.py`).
4. Start the server. `requirements.txt` is installed on every deploy.

## Optional: /restart

`main.py` adds an owner-only `/restart` command when `SILLYDEV_API_KEY` and `SILLYDEV_SERVER`
are set. It uses the [`sillydev`](https://sillydev.co.uk/docs/panel) Python SDK, so uncomment
`sillydev` in `requirements.txt`. Create the API key in the panel under Account, API keys,
limited to this one server and the `control.restart` permission.
