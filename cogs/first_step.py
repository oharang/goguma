import discord
from discord.ext import commands
from discord import app_commands


class FirstStep(commands.Cog):
    def __init__(self, client):
        self.client = client

    @commands.Cog.listener()
    async def on_ready(self):
        print("[INFO] COG :: First_step is ready!")

    @app_commands.command(name="일단")
    async def greeting(self, interaction: discord.Interaction):
        await interaction.response.send_message("고구마를 죽여")


async def setup(client):
    await client.add_cog(FirstStep(client))