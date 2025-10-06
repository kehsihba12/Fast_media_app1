from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    
    database_url: str
    
    class config():
        env_file = '.env'


from dotenv import load_dotenv
load_dotenv()

from app.config import Settings
settings = Settings()
print(settings.database_url)



