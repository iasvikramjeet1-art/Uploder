

from os import environ

API_ID = int(environ.get("API_ID", "24401265"))
API_HASH = environ.get("API_HASH", "628f9742666d8b5e437d37adaa453234")
BOT_TOKEN = environ.get("BOT_TOKEN", "8047366631:AAEvEYIftCky_5Btj7b6BfGnQl4ADECmMKQ")

# Force Subscribe Configuration
FORCE_SUB_CHANNEL = environ.get("FORCE_SUB_CHANNEL", "roxybasicneedbot1")  # Channel username without @, 
FORCE_SUB_CHANNEL_LINK = environ.get("FORCE_SUB_CHANNEL_LINK", "https://t.me/roxybasicneedbot1")  # Channel link

# Admin Configuration
ADMINS = list(map(int, environ.get("ADMINS", "7899422608").split()))

# Optional: Bot Owner ID
OWNER_ID = int(environ.get("OWNER_ID", "7899422608"))

# Database URL (if you want to add database support later)
DATABASE_URL = environ.get("DATABASE_URL", "")


