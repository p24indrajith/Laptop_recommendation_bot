import logging
import requests
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# ==========================
# 🔧 CONFIGURATION
# ==========================
BOT_TOKEN = "Your_Token"  # replace with your bot token
CHATFLOW_ID = "Your_Chatflow_ID"  # replace with your chatflow ID

# If Flowise is running locally on port 3000
FLOWISE_API = f"http://localhost:3000/api/v1/prediction/{CHATFLOW_ID}"

# ==========================
# LOGGING
# ==========================
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logger = logging.getLogger(__name__)

# ==========================
# HANDLERS
# ==========================
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Send a welcome message when the /start command is issued."""
    await update.message.reply_text("Hello! I'm your Flowise-powered bot 🚀. Ask me anything!")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle incoming messages and forward to Flowise."""
    user_message = update.message.text
    user_id = update.message.from_user.id
    logger.info(f"Received message from {user_id}: {user_message}")

    try:
        # Call Flowise API
        response = requests.post(
            FLOWISE_API,
            json={"question": user_message},
            headers={"Content-Type": "application/json"},
            timeout=30,
        )

        if response.status_code == 200:
            flowise_reply = response.json().get("text", "⚠️ No reply from Flowise.")
            await update.message.reply_text(flowise_reply)
        else:
            logger.error(f"Flowise API Error: {response.status_code} - {response.text}")
            await update.message.reply_text("⚠️ Sorry, I couldn’t reach Flowise API.")

    except Exception as e:
        logger.error(f"Error calling Flowise API: {e}")
        await update.message.reply_text("❌ Error: Could not connect to Flowise.")

# ==========================
# MAIN FUNCTION
# ==========================
def main():
    """Start the bot."""
    application = Application.builder().token(BOT_TOKEN).build()

    # Commands
    application.add_handler(CommandHandler("start", start))

    # Messages
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    logger.info("✅ Bot is running... Press Ctrl+C to stop.")
    application.run_polling()

if __name__ == "__main__":
    main()
