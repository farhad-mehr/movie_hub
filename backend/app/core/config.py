from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    db_type: str
    db_driver: str
    db_user: str
    db_user_password: str
    db_ip_address: str
    db_port: int
    db_name: str
    secret_key: str
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()  # type:ignore
