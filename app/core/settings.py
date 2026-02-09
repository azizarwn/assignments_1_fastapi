from pydantic_settings import BaseSettings

# metode untuk membuat konfigurasi di dalah aplikasi yg kita buat
class Settings(BaseSettings):
    APP_NAME: str = "FastApi Assignments #1"
    VERSION: str = "0.0.1"
    
settings = Settings()