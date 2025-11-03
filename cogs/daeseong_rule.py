import discord
from discord.ext import commands
from discord import app_commands

class DSRule(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    # 명령어가 봇에 로드되었을 때 출력
    @commands.Cog.listener()
    async def on_ready(self):
        print("[INFO] COG :: DSRule is ready!")

    # 명령어 처리 함수
    @app_commands.command(name="머성강령", description="머성생활 행동강령")
    async def show_task(self, interaction: discord.Interaction):
        embed = discord.Embed(title="🫡 머성생활 행동강령", color=discord.Color.purple())
        embed.add_field(name="1️⃣", value="정치 드립을 치지 않는다.", inline=False)
        embed.add_field(name="2️⃣", value="여캠, 인방 드립을 치지 않는다.", inline=False)
        embed.add_field(name="3️⃣", value="헛소리를 치지 않는다.", inline=False)
        embed.add_field(name="4️⃣", value="자기만 아는 드립을 치지 않는다.", inline=False)
        try:
            await interaction.response.send_message(embed=embed)
        except Exception as e:
            print("[ERROR] DSRule: {e}")



async def setup(client):
    await client.add_cog(DSRule(client))