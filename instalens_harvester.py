import os
import telebot
import instaloader
from datetime import datetime

# === CONFIGURATION LAYER ===
# ⚠️ Apne values yahan bracket ke andar daal do bhai
TOKEN = "YOUR_TELEGRAM_BOT_TOKEN" 
DUMMY_USER = "username dalo "

# 🍪 Chrome/Kiwi browser se nikali hui cookies yahan paste karo
SESSION_ID = "YOUR_SESSION_ID_HERE"
CSRF_TOKEN = "YOUR_CSRF_TOKEN_HERE"

print("[*] OSINT Daemon Active. Initialize session and trigger /start on the administrative node.")
bot = telebot.TeleBot(TOKEN)

def get_instagram_info(username):
    loader = instaloader.Instaloader()
    try:
        # Injecting Chrome session parameters directly to bypass the 403 / Checkpoint Wall
        loader.context._session.cookies.set("sessionid", SESSION_ID, domain=".instagram.com")
        loader.context._session.cookies.set("csrftoken", CSRF_TOKEN, domain=".instagram.com")
        loader.context.username = DUMMY_USER
        
        print(f"[*] Session cookies injected for proxy entity: {DUMMY_USER}. Scraping...")
        
        # Resolving target node data graph post-authentication
        profile = instaloader.Profile.from_username(loader.context, username)
        
        info = {
            "👤 Target Username": profile.username,
            "📛 Full Name Matrix": profile.full_name if profile.full_name else "Null Descriptor",
            "🆔 Profile Network ID": profile.profile_id,
            "👥 Follower Metrics": profile.followers,
            "➡️ Following Metrics": profile.followees,
            "📸 Media Count Node": profile.mediacount,
            "📝 Biography Structure": profile.biography or "Null Descriptor",
            "🔒 Account Integrity": "Private" if profile.is_private else "Public",
            "🔗 Direct Resource URI": f"https://instagram.com/{profile.username}"
        }
        return info
    except Exception as e:
        return {"❌ Extraction Exception": str(e)}

@bot.message_handler(commands=['start'])
def send_welcome(message):
    welcome_payload = (
        "📊 *INSTALENS: PUBLIC METADATA HARVESTER*\n"
        "========================================\n"
        "Administrative endpoint connected successfully.\n\n"
        "👉 Provide the target public handle/username string below to initiate social graph schema ingestion.\n\n"
        "*Principal Analyst:* Aryan Kacher\n"
        "*Classification:* Open-Source Intelligence (OSINT)"
    )
    bot.reply_to(message, welcome_payload, parse_mode='Markdown')

@bot.message_handler(func=lambda m: True)
def handle_username(message):
    username = message.text.strip().replace("@", "")
    bot.send_message(message.chat.id, f"🔍 Running authenticated cookie-routing query for string vector: @{username}")
    
    # Executing localized metadata extraction architecture
    info = get_instagram_info(username)
    
    response = "📊 *METADATA EXTRACTION MATRIX LOGS*\n========================================\n\n"
    response += "\n".join(f"*{k}* : `{v}`" for k, v in info.items())
    
    bot.send_message(message.chat.id, response, parse_mode='Markdown')

if __name__ == '__main__':
    bot.polling()
    
