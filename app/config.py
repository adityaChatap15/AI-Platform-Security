import os

# Read the .env file manually and load into environment variables
def load_env_file():
    env_file = os.path.join(os.path.dirname(os.path.dirname(__file__)), ".env")

    if not os.path.exists(env_file):
        return

    file = open(env_file, "r")
    lines = file.readlines()
    file.close()

    for line in lines:
        line = line.strip()
        # Skip empty lines and comments
        if line == "" or line.startswith("#"):
            continue
        # Split on first "=" sign
        if "=" in line:
            key, value = line.split("=", 1)
            key = key.strip()
            value = value.strip().strip("'").strip('"')
            os.environ[key] = value

# Load the .env file at startup
load_env_file()

# Simple settings object to hold config values
class Settings:
    def __init__(self):
        self.api_key = os.environ.get("API_KEY", "")
        self.gemini_api_key = os.environ.get("GEMINI_API_KEY", "")

# Global settings instance used across the app
settings = Settings()
