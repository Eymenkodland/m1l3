import discord
from discord.ext import commands
from config import TOKEN

# Bot için gerekli ayarlar
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

# Bot açıldığında çalışır
@bot.event
async def on_ready():
    print(f"Bot giriş yaptı: {bot.user}")

# 4 işlem komutu
# Kullanım: !hesapla toplama 5 3
@bot.command()
async def hesapla(ctx, islem: str, sayi1: float, sayi2: float):
    """
    4 işlem yapar
    İşlemler: toplama, cikarma, carpma, bolme
    """

    if islem == "toplama":
        sonuc = sayi1 + sayi2

    elif islem == "cikarma":
        sonuc = sayi1 - sayi2

    elif islem == "carpma":
        sonuc = sayi1 * sayi2

    elif islem == "bolme":
        if sayi2 == 0:
            await ctx.send("❌ Sıfıra bölme yapılamaz!")
            return
        sonuc = sayi1 / sayi2

    else:
        await ctx.send("❌ Hatalı işlem! (toplama, cikarma, carpma, bolme)")
        return

    await ctx.send(f"🧮 **Sonuç:** {sonuc}")

# Botu çalıştır
bot.run(TOKEN)