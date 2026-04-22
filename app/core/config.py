from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    API_KEY: str
    API_SECRET: str
    REDIRECT_URI: str
    MOBILE_NUMBER: str
    TOTP_SECRET: str
    USER_PIN: str
    REDIS_HOST: str = "localhost"

    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()