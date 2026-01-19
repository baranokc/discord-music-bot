import discord
from discord.ext import commands
import yt_dlp

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="-", intents=intents)

ydl_opts = {"format": "bestaudio/best","noplaylist": True,}

ffmpeg_options = {
    'before_options': '-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5',
    'options': '-vn -b:a 96k'
}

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
    
    async with ctx.typing():    
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(f"ytsearch:{search}", download=False)
            url = info["entries"][0]["url"]
            title = info["entries"][0]["title"]
        source = await discord.FFmpegOpusAudio.from_probe(url, **ffmpeg_options)
        if ctx.voice_client.is_playing():
            ctx.voice_client.stop()
        ctx.voice_client.play(source)
        await ctx.send(f"Now playing: **{title}** by {ctx.author.mention}")
@bot.command()
async def leave(ctx):
    await ctx.voice_client.disconnect()

@bot.command()
async def stop(ctx):
    if ctx.voice_client.is_playing():
        ctx.voice_client.stop()
        await ctx.message.add_reaction("😢")
    else:
        await ctx.send("I'm not playing music so I can't stop sorry")

bot.run("YOUR_BOT_TOKEN")






