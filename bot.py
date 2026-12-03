import requests
import discord
from discord.ext import commands
import random

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print("Bot conectado!")

@bot.command()
async def ping(ctx):
    await ctx.send(f"Ping: {round(bot.latency * 1000)}ms")

@bot.command()
async def oi(ctx):
    await ctx.send(f"Olá, {ctx.author.mention}!")

@bot.command()
async def dado(ctx):
    await ctx.send(f"🎲 Resultado: {random.randint(1, 6)}")

@bot.command()
async def membros(ctx):
    await ctx.send(f"Membros: {ctx.guild.member_count}")

def get_duck_image_url():
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']




@bot.command('duck')
async def duck(ctx):
    '''The duck command returns the photo of the duck'''
    print('hello')
    image_url = get_duck_image_url()
    await ctx.send(image_url)




def get_player_image_url():
    return random.choice([
        "https://upload.wikimedia.org/wikipedia/commons/c/c0/Neymar_Junior_Brazil_V_Morocco_13_June_2026-40.jpg",
        "https://upload.wikimedia.org/wikipedia/commons/b/b2/Lionel_Messi_Argentina_v_Egypt_7_July_2026-112%28cropped%29.jpg",
        "https://upload.wikimedia.org/wikipedia/commons/2/26/Cristiano_Ronaldo_Croatia_v_Portugal_2_July_2026-075_%28cropped%29.jpg"
    ])


@bot.command("jogador")
async def jogador(ctx):
    image_url = get_player_image_url()
    await ctx.send(image_url)

@bot.command()
async def check(ctx):
    if ctx.message.attachments:
        for attachment in ctx.message.attachments:
            if attachment.content_type and attachment.content_type.startswith("image/"):
                file_name = f"{attachment.id}_{attachment.filename}"
                await attachment.save(f"./{file_name}")
                await ctx.send(f"Imagem salva em ./{file_name}")
            else:
                await ctx.send("Envie apenas imagens!")
    else:
        await ctx.send("Você esqueceu de enviar a imagem :(")



bot.run("MTUxNzI1Mzk3OTQ4NTI0NTQ3MQ.Gc8JUG.CcCsRwEKeLxYvEaNJ50XEJ1ACV_vjGKEt-MLqo")