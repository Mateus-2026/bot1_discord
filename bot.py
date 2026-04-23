import discord
from discord.ext import commands
import random
import os
import requests

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'Estou logado como {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Olá! eu sou o bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def ajuda(ctx):
    """Mostra todos os comandos disponíveis automaticamente"""
    embed = discord.Embed(
        title="Menu", 
        description="Confira tudo o que eu posso fazer por você:", 
        color=0x2ecc71
    )
    for comando in bot.commands:
        descricao = comando.help if comando.help else "Comando disponível."
        embed.add_field(
            name=f"!{comando.name}", 
            value=descricao, 
            inline=False
        )
    
    await ctx.send(embed=embed)

@bot.command()
async def cara_ou_coroa(ctx):
    resultado = random.choice(['Cara', 'Coroa'])

    if resultado == 'Cara':
        emoji = '🪙 (Cara)'

    if resultado == 'Coroa':
        emoji = '👑 (Coroa)'
    await ctx.send(f'O resultado sorteado foi {emoji}')


@bot.command(name="roll")
async def roll(ctx, dice: str):
    try:
        rolls, limit = map(int, dice.split('d'))
        result = ', '.join(str(random.randint(1, limit)) for r in range(rolls))
        await ctx.send(f"🎲 {result}")
    except:
        await ctx.send("Use o formato NdN (ex: !roll 2d6)")


@bot.command()
async def joined(ctx, member: discord.Member):
    """Says when a member joined."""
    await ctx.send(f'{member.name} joined {discord.utils.format_dt(member.joined_at)}')

@bot.command()
async def meme1(ctx):
    with open('images/meme_M1L5.png', 'rb') as f:
        #Vamos armazenar o arquivo convertido da biblioteca do Discord nesta variável!
        picture = discord.File(f)
    # Podemos então enviar esse arquivo como um parâmetro
    await ctx.send(file=picture)

@bot.command()
async def meme2(ctx):
    with open('images/meme2_M1L5.png', 'rb') as f:
        #Vamos armazenar o arquivo convertido da biblioteca do Discord nesta variável!
        picture = discord.File(f)
    # Podemos então enviar esse arquivo como um parâmetro
    await ctx.send(file=picture)

@bot.command()
async def meme3(ctx):
    with open('images/meme3_M1L5.png', 'rb') as f:
        #Vamos armazenar o arquivo convertido da biblioteca do Discord nesta variável!
        picture = discord.File(f)
    # Podemos então enviar esse arquivo como um parâmetro
    await ctx.send(file=picture)

#Função criada após o comando usado apenas com uma imagem:       
def img_aleatoria():
    img = random.choice(os.listdir('images')) 
    return img 
@bot.command()
async def meme(ctx):
    #Com uso da função
    with open(f'images/{img_aleatoria()}', 'rb') as f:
         picture = discord.File(f)
    await ctx.send(file=picture)

def get_duck_image_url():    
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']

@bot.command('duck')
async def duck(ctx):
    '''Uma vez que chamamos o comando duck, o programa chama a função get_duck_image_url '''
    image_url = get_duck_image_url()
    await ctx.send(image_url)


bot.run("TOKEN")
