import discord
from discord.ext import commands
import random
import os
from dotenv import load_dotenv

# Carga de variables de entorno
load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

# Intents necesarios para que el bot comprenda que datos debe recibir y en que canales
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

resultado = []
dias = [
    "Lunes",
    "Martes",
    "Miércoles",
    "Jueves",
    "Viernes",
    "Sábado",
    "Domingo"
]

grupos = [
    "Python",
    "Scratch",
    "Roblox",
    "Blender",
    "Python PRO",
    "Disenio Web",
]

for dia, grupo in zip(dias, grupos):
    resultado.append(f"{dia} - {grupo}")

# La libreria Discord.py llama este evento para indicar que ya se hizo la conexion y es posible usar los demas comandos
@bot.event
async def on_ready():
    print(f"Bot conectado como {bot.user}")

# Comando !kodland_groups me permite mostrar los grupos asignados cada dia (Es una simulacion)
@bot.command()
async def kodland_groups(ctx):
    await ctx.send("\n".join(resultado))

# Comando !hello me permite saludar al autor
@bot.command()
async def hello(ctx):
    await ctx.send(f"Hola tutor {ctx.author.mention} 👋")

# El comando !server muestra el nombre del duenio del servidor y accede a la cantidad de miembros dentro del mismo
@bot.command()
async def server(ctx):
    server_name = ctx.guild.name
    member_count = ctx.guild.member_count
    await ctx.send(
        f"--Servidor: {server_name}\n-- Miembros: {member_count}"
    )

# Con el comando !random_message nos aparece un mensaje aleatorio de un elemento de una lista.
@bot.command()
async def random_message(ctx):
    respuestas = [
        "FLask es un framework web ",
        "Con Aiogram se crean bots de Telegram (REALMENTE NO LO HE USADO MUCHO XD) ",
        "Con Tkinter puedes hacer interfaces graficas en Python",
        "Con la libreria Discord.py podemos hacer bots automatizados en Discord APP"
    ]
    await ctx.send(random.choice(respuestas))

#Con el metodo run ejecutamos mi bot
bot.run(TOKEN)
