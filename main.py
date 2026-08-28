import os
import discord
from discord.ext import commands
from dotenv import load_dotenv

# ---------------- LOAD .ENV ----------------

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")

# ---------------- CONFIG ----------------

PREFIX = "Em!"

# ----------------------------------------

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(
    command_prefix=PREFIX,
    intents=intents,
    help_command=None
)



# ---------------- BOT READY ----------------

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

    await bot.change_presence(
        status=discord.Status.dnd,
        activity=discord.Activity(
            type=discord.ActivityType.watching,
            name="Em!help | By Not_BoiXD"
        )
    )


# ---------------- BASIC EMBED ----------------

@bot.command()
@commands.has_permissions(administrator=True)
async def embed(ctx, *, message):

    embed_message = discord.Embed(
        title="📢 Announcement",
        description=message,
        color=discord.Color.blue()
    )

    embed_message.set_footer(
        text=f"Requested by {ctx.author}"
    )

    await ctx.send(embed=embed_message)


# ---------------- CUSTOM EMBED ----------------

@bot.command()
@commands.has_permissions(administrator=True)
async def customembed(ctx, title, *, description):

    embed_message = discord.Embed(
        title=title,
        description=description,
        color=discord.Color.purple()
    )

    embed_message.set_author(
        name=ctx.guild.name
    )

    embed_message.set_footer(
        text="Embed Bot"
    )

    await ctx.send(embed=embed_message)


# ---------------- CHANGE WATCHING STATUS ----------------

@bot.command()
@commands.has_permissions(administrator=True)
async def watching(ctx, *, text):

    await bot.change_presence(
        status=discord.Status.dnd,
        activity=discord.Activity(
            type=discord.ActivityType.watching,
            name=text
        )
    )

    await ctx.send(f"✅ Status changed to: Watching {text}")


# ---------------- SET DND STATUS ----------------

@bot.command()
@commands.has_permissions(administrator=True)
async def dnd(ctx):

    await bot.change_presence(
        status=discord.Status.dnd,
        activity=discord.Activity(
            type=discord.ActivityType.watching,
            name="the server 👀"
        )
    )

    await ctx.send("🔴 Bot status changed to Do Not Disturb.")


# ---------------- CHANGE BOT NICKNAME ----------------

@bot.command()
@commands.has_permissions(administrator=True)
async def name(ctx, *, new_name):

    try:
        await ctx.guild.me.edit(nick=new_name)

        await ctx.send(
            f"✅ My nickname has been changed to **{new_name}**!"
        )

    except discord.Forbidden:
        await ctx.send(
            "❌ I don't have permission to change my nickname."
        )


# ---------------- ERROR HANDLER ----------------

@bot.event
async def on_command_error(ctx, error):

    if isinstance(error, commands.MissingPermissions):
        await ctx.send(
            "❌ You need **Administrator permission** to use this command."
        )

    elif isinstance(error, commands.MissingRequiredArgument):
        await ctx.send(
            "❌ Missing an argument for this command."
        )

    elif isinstance(error, commands.CommandNotFound):
        return

    else:
        print(error)


# ---------------- HELP COMMAND ----------------

@bot.command()
async def help(ctx):
    prefix = ctx.prefix

    embed = discord.Embed(
        title="🤖 Embed Bot Commands",
        description=(
            f"Here are all the available commands.\n"
            f"Current prefix: `{prefix}`"
        ),
        color=discord.Color.blue()
    )

    # Basic Embed
    embed.add_field(
        name=f"📢 {prefix}embed <message>",
        value=(
            "Sends a basic embed message.\n"
            f"**Example:** `{prefix}embed Welcome to the server!`"
        ),
        inline=False
    )

    # Custom Embed
    embed.add_field(
        name=f"✨ {prefix}customembed <title> <description>",
        value=(
            "Creates a custom embed with your own title and description.\n"
            f"**Example:** `{prefix}customembed Rules Please follow the server rules!`"
        ),
        inline=False
    )

    # Watching Status
    embed.add_field(
        name=f"👀 {prefix}watching <text>",
        value=(
            "Changes the bot's activity to **Watching**.\n"
            f"**Example:** `{prefix}watching anime`"
        ),
        inline=False
    )

    # DND Status
    embed.add_field(
        name=f"🔴 {prefix}dnd",
        value=(
            "Changes the bot's status to **Do Not Disturb**."
        ),
        inline=False
    )

    # Change Name
    embed.add_field(
        name=f"✏️ {prefix}name <new name>",
        value=(
            "Changes the bot's nickname in the current server.\n"
            f"**Example:** `{prefix}name My Embed Bot`"
        ),
        inline=False
    )

    # Help Command
    embed.add_field(
        name=f"❓ {prefix}help",
        value="Shows this help menu.",
        inline=False
    )

    embed.set_footer(
        text=f"Use {prefix} before every command"
    )

    await ctx.send(embed=embed)
    
        # ---------------- RUN BOT ----------------

if TOKEN is None:
    print("❌ DISCORD_TOKEN was not found in the .env file.")
else:
    bot.run(TOKEN)