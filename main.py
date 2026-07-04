import discord
from discord.ext import commands
from discord import app_commands
import os
from keep_alive import keep_alive

# Botの設定
class MyBot(commands.Bot):
    def __init__(self):
        # 必要なインテントを有効化
        intents = discord.Intents.default()
        intents.members = True # メンバー管理に必要
        super().__init__(command_prefix="!", intents=intents)

    async def setup_hook(self):
        # スラッシュコマンドをDiscordサーバーに同期
        await self.tree.sync()
        print("Botが起動し、コマンドが同期されました！")

bot = MyBot()

# --- スラッシュコマンド：認証とロール付与 ---
@bot.tree.command(name="verify", description="認証を行い、指定したロールを付与します")
@app_commands.describe(role="付与したいロールを選択してください")
async def verify(interaction: discord.Interaction, role: discord.Role):
    """
    コマンドのオプションとして `role` を受け取ります。
    DiscordのUI上で、サーバー内のロール一覧から選択できるようになります。
    """
    # 実行したユーザー（メンバー）を取得
    member = interaction.user

    try:
        # ユーザーにロールを付与
        await member.add_roles(role)
        # 成功メッセージ（ephemeral=True で実行した本人にしか見えないようにする）
        await interaction.response.send_message(f"認証完了！ {member.mention} に `{role.name}` ロールを付与しました。", ephemeral=True)
        
    except discord.Forbidden:
        # Botの権限が足りない場合のエラーハンドリング
        await interaction.response.send_message("❌ エラー：Botにロールを付与する権限がないか、付与しようとしたロールがBotの権限より上にあります。", ephemeral=True)
    except Exception as e:
        await interaction.response.send_message(f"❌ 予期せぬエラーが発生しました: {e}", ephemeral=True)

# Webサーバーを起動
keep_alive()

# 環境変数からトークンを読み込んでBotを起動
# Renderの環境変数(Environment Variables)で設定します
TOKEN = os.environ.get("DISCORD_TOKEN")
if TOKEN:
    bot.run(TOKEN)
else:
    print("エラー: DISCORD_TOKENが設定されていません。")
