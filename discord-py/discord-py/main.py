"""A small discord.py bot with a /ping command, ready to deploy to Silly Development.

Run it with `python main.py`. The token is read from the DISCORD_TOKEN environment variable,
or from a .env file next to this one (copy .env.example to .env to start).
"""

import os

import discord
from discord import app_commands
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.environ.get("DISCORD_TOKEN")
if not TOKEN:
    raise SystemExit("Set DISCORD_TOKEN in .env, or in your server's settings on Silly Development.")

# Slash commands need no privileged intents.
client = discord.Client(intents=discord.Intents.default())
tree = app_commands.CommandTree(client)


@client.event
async def on_ready() -> None:
    # Registers the commands with Discord. New commands can take a minute to appear.
    await tree.sync()
    print(f"Logged in as {client.user} ({client.user.id})")


@tree.command(description="Check that the bot is alive")
async def ping(interaction: discord.Interaction) -> None:
    await interaction.response.send_message(f"Pong! {round(client.latency * 1000)} ms")


# Optional: a /restart command for you alone, using the Silly Development API.
# Needs `pip install sillydev` (see requirements.txt) and three settings:
#   SILLYDEV_API_KEY  an API key limited to this server with the control.restart permission
#   SILLYDEV_SERVER   the server's 8-character identifier from the panel
#   OWNER_ID          your Discord user ID
if os.environ.get("SILLYDEV_API_KEY") and os.environ.get("SILLYDEV_SERVER"):
    from sillydev import AsyncSillyDev

    OWNER_ID = int(os.environ.get("OWNER_ID") or 0)

    @tree.command(description="Restart the bot (owner only)")
    async def restart(interaction: discord.Interaction) -> None:
        if interaction.user.id != OWNER_ID:
            await interaction.response.send_message("Only the bot's owner can do that.", ephemeral=True)
            return

        await interaction.response.send_message("Restarting, back in a moment.", ephemeral=True)
        # The restart stops this very process, so there is nothing to wait for afterwards.
        async with AsyncSillyDev() as sillydev:
            await sillydev.panel.servers.power(os.environ["SILLYDEV_SERVER"], "restart")


client.run(TOKEN)
