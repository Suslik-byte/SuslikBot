"""Agil — Lesson 1 starter.
Install: py -3 -m pip install discord.py
Run:     pip
macOS/Linux: use python3 instead of py -3.
"""
from email import message_from_binary_file
from tkinter import image_types

import discord
import random
from discord import app_commands

TOKEN = "MTU2NDY2NTc5NzY3NzI5MzU3OA.Gebk9g.JQLb3d9HFSPc3E3N44o2AAtFU264Can5P1jWXw"
GUILD_ID = 1564666604015460372  # Paste the numeric test server ID here.

STARTING_COINS = 100
WORK_REWARD = 10
wallets = {}  # During this lesson, wallets live in memory.


# PREPARED: Discord connection and command registration.
class LessonBot(discord.Client):
    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True
        super().__init__(intents=intents)
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        guild = discord.Object(id=GUILD_ID)
        self.tree.copy_global_to(guild=guild)
        await self.tree.sync(guild=guild)
        print("Commands ready. Try /hello in your test server.")


client = LessonBot()


@client.event
async def on_ready():
    print(f"Online as {client.user}")


# FIRST EDIT: change the greeting, restart, and try /hello.
@client.tree.command(name="suslik", description="Meet our bot")
async def hello(interaction: discord.Interaction):
    await interaction.response.send_message("Hello suslik!1!")

@client.tree.command(name="balance", description="Check your balance")
async def balance(interaction: discord.Interaction):
    if interaction.user.id not in wallets:
        wallets[interaction.user.id] = 100
    await interaction.response.send_message(f"Hello {interaction.user.display_name} your balance is {wallets[interaction.user.id]}")

@client.tree.command(name="work", description="Earn money")
async def work(interaction: discord.Interaction):
    if interaction.user.id not in wallets:
        wallets[interaction.user.id] = 100
    wallets[interaction.user.id] += random.randint(5, 25)
    await interaction.response.send_message(f"You gained coins! your balance is {wallets[interaction.user.id]}")


@client.tree.command(name="coinflip", description="Flip the coin")
async def coins(interaction: discord.Interaction, bet: int, side:str):
    if interaction.user.id not in wallets:
        wallets[interaction.user.id] = 100
    if wallets[interaction.user.id] < bet:
      await interaction.response.send_message(f"You have not enough money to bet {bet} coins.")
    else:
        coin_sides = ["орел", "решка"]
        answer = random.choice(coin_sides)
        if answer==side:
            wallets[interaction.user.id] += bet
            await interaction.response.send_message(f"you got {answer}, you have won your bet. Your balance is {wallets[interaction.user.id]}")
        else:
            wallets[interaction.user.id] -= bet
            await interaction.response.send_message(f"you got {answer}, you have lost your bet. Your balance is {wallets[interaction.user.id]}")

@client.tree.command(name="rob", description="Steal a coin from other people")
async def rob(interaction: discord.Interaction, member: discord.Member, amount: int):
    if interaction.user.id not in wallets:
        wallets[interaction.user.id] = 100
    if member.id not in wallets:
        wallets[member.id] = 100

    if amount < 0:
        await interaction.response.send_message(f"You can't rob negative amounts")
        return

    if wallets[member.id] < amount:
        await interaction.response.send_message(f"Person who you want rob haven't enough money")

    else:
        robbery= ["success", "fail"]
        result = random.choice(robbery)
        if result == "success":
            wallets[member.id] -= amount
            wallets[interaction.user.id] += amount
            await interaction.response.send_message(f"You successfully rob, your updated balance is {wallets[interaction.user.id]}")
        else:
            wallets[interaction.user.id] -= amount * 2
            await interaction.response.send_message(f'You got caught! We took {amount * 2} coins from your balance as punishment, your updated balance is {wallets[interaction.user.id]}')

@client.tree.command(name="gift", description="Gift coin to other people")
async def gift(interaction: discord.Interaction, member: discord.Member, amount: int):
    if member.id not in wallets:
        wallets[member.id] = 100

    if interaction.user.id not in wallets:
        wallets[interaction.user.id] = 100


    if amount > wallets[interaction.user.id]:
        await interaction.response.send_message(f"You haven't enough money to gift {amount} coins")
        return

    wallets[member.id] += amount
    wallets[interaction.user.id] -= amount
    await interaction.response.send_message(f"You successfully gift {amount} coins")

@client.event
async def on_message(message: discord.Message):
    banned_messages = ["candy", "конфетка"]
    for banned_message in banned_messages:
        if banned_message in message.content.lower():
            await message.delete()




if __name__ == "__main__":
    if TOKEN == "PASTE_BOT_TOKEN_HERE" or GUILD_ID <= 0:
        raise SystemExit("Fill in TOKEN and GUILD_ID at the top, then run again.")
    client.run(TOKEN)
print("hello world")