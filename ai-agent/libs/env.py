from dotenv import load_dotenv
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """

    """
    openai_api_base: str
    openai_api_key: str
    base_dir: str
    loglevel: str = 'INFO'

load_dotenv()
SETTINGS = Settings()
