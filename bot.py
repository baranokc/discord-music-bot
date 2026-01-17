import discord
from discord.ext import commands
import yt_dlp

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="-", intents=intents)

ydl_opts = {"format": "bestaudio/best","noplaylist": True,}

@bot.event
async def on_ready():
    print("I am ready for playing some music")

@bot.command()
async def join(ctx):
    if ctx.author.voice:
        channel = ctx.author.voice.channel
        await channel.connect()
    else:
        await ctx.send("I cant play music for you if you are not in a voice channel")

@bot.command()
async def play(ctx, *, search):
    if not ctx.voice_client:
        await ctx.invoke(join)
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(f"ytsearch:{search}", download=False)
        url = info["entries"][0]["url"]
    source = await discord.FFmpegOpusAudio.from_probe(url)
    if ctx.voice_client.is_playing():
        ctx.voice_client.stop()
    ctx.voice_client.play(source)
    await ctx.send("Now playing: {search}")
@bot.command()
async def leave(ctx):
    await ctx.voice_client.disconnect()

bot.run("YOUR_BOT_TOKEN")




