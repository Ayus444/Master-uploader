import os

class Config(object):
    BOT_TOKEN = os.environ.get("BOT_TOKEN", "7889827043:AAH5KTrUZ0m_XQLJrZ8h1mhWgHrahwYEy1E")  # Ensure correct key name
    API_ID = int(os.environ.get("API_ID", "22581733"))  # Added key name and default value
    API_HASH = os.environ.get("API_HASH", "7566320747:AAGGC1qzys2mz6JAkMq4WT1XzpdKCEN2Huw")  # Added key name for consistency

    AUTH_USER = os.environ.get("AUTH_USERS", "6530997270").split(',')
    AUTH_USERS = [int(user_id) for user_id in AUTH_USER]  # Ensuring list of integers

    HOST = os.environ.get("HOST", "https://api.masterapi.tech")  # Keeping HOST configurable
    CREDIT = os.environ.get("CREDIT", "𝙎𝘼𝙄𝙉𝙄 𝘽𝙊𝙏𝙎")  # Making CREDIT an environment variable for flexibility
