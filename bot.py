#!/usr/bin/env python3
"""
Telegram Translation Bot
Auto-translates between English and Russian
"""

from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from deep_translator import GoogleTranslator
import re

class TranslationBot:
    def __init__(self, token):
        self.token = token
    
    def detect_language(self, text):
        """Detect if text is Russian (Cyrillic) or English"""
        # Check if text contains Cyrillic characters
        cyrillic_pattern = re.compile('[а-яА-ЯёЁ]')
        if cyrillic_pattern.search(text):
            return 'ru'  # Russian detected
        else:
            return 'en'  # Assume English
    
    async def start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Send welcome message when /start is issued."""
        welcome_message = (
            "👋 Welcome to English ↔ Russian Translation Bot!\n\n"
            "🇬🇧 Send English → I translate to Russian 🇷🇺\n"
            "🇷🇺 Send Russian → I translate to English 🇬🇧\n\n"
            "Just send me any text and I'll automatically detect and translate it!\n\n"
            "Commands:\n"
            "/help - Show help message"
        )
        await update.message.reply_text(welcome_message)
    
    async def help_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Send help message."""
        help_text = (
            "📖 How to use:\n\n"
            "Simply send me text in English or Russian!\n\n"
            "🇬🇧 English text → Translated to Russian 🇷🇺\n"
            "🇷🇺 Russian text → Translated to English 🇬🇧\n\n"
            "Example:\n"
            "You: Hello, how are you?\n"
            "Bot: Привет, как дела?\n\n"
            "You: Привет, как дела?\n"
            "Bot: Hello, how are you?\n\n"
            "The bot automatically detects your language!"
        )
        await update.message.reply_text(help_text)
    
    async def translate_message(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Translate the user's message."""
        text = update.message.text
        
        try:
            # Send typing action
            await update.message.chat.send_action('typing')
            
            # Detect the source language
            source_lang = self.detect_language(text)
            
            # Set target language (opposite of source)
            if source_lang == 'ru':
                target_lang = 'en'
                source_flag = '🇷🇺'
                target_flag = '🇬🇧'
            else:
                target_lang = 'ru'
                source_flag = '🇬🇧'
                target_flag = '🇷🇺'
            
            # Translate the text
            translator = GoogleTranslator(source=source_lang, target=target_lang)
            translation = translator.translate(text)
            
            response = (
                f"{translation}\n\n"
                f"{source_flag} → {target_flag}"
            )
            
            await update.message.reply_text(response)
            
        except Exception as e:
            error_message = (
                "❌ Sorry, I couldn't translate that.\n"
                f"Error: {str(e)}\n\n"
                "Please make sure your text is in English or Russian."
            )
            await update.message.reply_text(error_message)
    
    def run(self):
        """Start the bot."""
        # Create application
        application = Application.builder().token(self.token).build()
        
        # Add handlers
        application.add_handler(CommandHandler("start", self.start))
        application.add_handler(CommandHandler("help", self.help_command))
        application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, self.translate_message))
        
        # Start the bot
        print("🤖 Bot is running...")
        print("🇬🇧 English → 🇷🇺 Russian")
        print("🇷🇺 Russian → 🇬🇧 English")
        application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == '__main__':
    # Replace 'YOUR_BOT_TOKEN_HERE' with your actual token from BotFather
    BOT_TOKEN = 'YOUR_BOT_TOKEN_HERE'
    
    if BOT_TOKEN == 'YOUR_BOT_TOKEN_HERE':
        print("❌ Error: Please add your bot token from @BotFather")
        print("Edit this file and replace YOUR_BOT_TOKEN_HERE with your token")
    else:
        bot = TranslationBot(BOT_TOKEN)
        bot.run()
```

**Remember:** Replace `YOUR_BOT_TOKEN_HERE` with your real token!

---

---

---
