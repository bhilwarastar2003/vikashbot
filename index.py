from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# Command: /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "👨‍💼 STOCK MARKET EXPERT 👨‍💼\n"
        "#news\n"
        "#ton\n"
        "#btc\n"
        "#educational\n\n"
        "📈 Stock Market Trading\n"
        "📊 Trading Raj\n"
        "💹 Share Market\n"
        "📱 UpStox\n"
        "📉 Banknifty\n"
        "🏦 HDFC Bank            🏦 Kotak Securities\n"
        "🏦 Motilal Oswal        👔 Raamdeo Agrawal\n"
        "👔 Radhakishan Damani   🦁 Rakesh Jhunjhunwala\n"
        "📲 Robinhood            🚀 Vijay Kedia\n"
        "🌐 FOREX Call           ₿  BITCOIN\n\n"
        "🥇 GOLD TRADE           🌎 FOREX MARKET\n"
        
        "📈 https://t.me/+e3Yt6hovxgQ3Mjk1\n"
        "📊 https://t.me/+e3Yt6hovxgQ3Mjk1\n"
        "💹 https://t.me/+e3Yt6hovxgQ3Mjk1\n"
        "🏦 https://t.me/+e3Yt6hovxgQ3Mjk1\n"
        "🚀 https://t.me/+e3Yt6hovxgQ3Mjk1\n\n"

       
    )

    await update.message.reply_text(text, disable_web_page_preview=True)

# Main
if __name__ == "__main__":
    TOKEN = "8485777382:AAFkgrolDb0asS1tQeLaucjUvCG83Xlb6ao"  # apna token dalna

    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))

    print("✅ Bot is running...")
    app.run_polling()
