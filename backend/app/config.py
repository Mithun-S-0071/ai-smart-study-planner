import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class Config:
    """
    Base configuration class
    """

    # Security
    SECRET_KEY = os.getenv("SECRET_KEY", "default_secret_key")

    # Firebase (optional path override)
    FIREBASE_KEY_PATH = os.getenv(
        "FIREBASE_KEY_PATH",
        "app/firebase/firebase_key.json"
    )

    # App settings
    DEBUG = os.getenv("DEBUG", "True") == "True"

    # JWT (for future login system)
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "jwt_secret_key")
    JWT_EXPIRATION_HOURS = int(os.getenv("JWT_EXPIRATION_HOURS", 24))

    # Pagination
    DEFAULT_PAGE_SIZE = 10
    MAX_PAGE_SIZE = 100


class DevelopmentConfig(Config):
    DEBUG = True


class ProductionConfig(Config):
    DEBUG = False


class TestingConfig(Config):
    TESTING = True
    DEBUG = True