import os

from dotenv import load_dotenv

load_dotenv()

class SettingsDataBase:
    DB_PASSWORD: str = os.getenv("DB_PASSWORD", "postgres")
    ECHO_SQL: bool = True