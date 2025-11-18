"""
应用配置文件
"""
from typing import List
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """应用配置类"""

    # 基本配置
    PROJECT_NAME: str = "RFWM API"
    VERSION: str = "1.0.0"
    ENVIRONMENT: str = "development"
    DEBUG: bool = True

    # 服务器配置 - 仅允许 localhost 访问
    HOST: str = "127.0.0.1"
    PORT: int = 7777

    # CORS配置 - 仅允许本地源访问
    ALLOWED_ORIGINS: List[str] = ["http://localhost:7777", "http://127.0.0.1:7777"]

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
