import os
from dotenv import load_dotenv

load_dotenv()

class Settings:

    app_env : str = os.getenv("APP_ENV")
    db_host : str = os.getenv("DB_HOST")
    db_port : int = int(os.getenv("DB_PORT", "5432"))
    db_name : str = os.getenv("DB_NAME")
    db_user : str = os.getenv("DB_USER")
    db_password : str = os.getenv("DB_PASSWORD")

    input_dir : str = os.getenv("INPUT_DIR")
    pricessed_dir : str = os.getenv("PROCESSED_DIR")