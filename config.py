import sys

if sys.version_info[:2] != (3, 14):
    raise RuntimeError(f"This project requires Python 3.14, found {sys.version.split()[0]}")

import os

from dotenv import load_dotenv

def get_google_api_key() -> str:
    """Load and return GOOGLE_API_KEY from the environment or project .env file."""
    load_dotenv()

    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise RuntimeError(
            "GOOGLE_API_KEY is not set. Add it to the project .env file "
            "or set it as an environment variable."
        )
    return api_key


def get_weather_api_key() -> str:
    """Load and return WEATHER_API_KEY from the environment or project .env file."""
    load_dotenv()

    api_key = os.getenv("WEATHER_API_KEY")
    if not api_key:
        raise RuntimeError(
            "WEATHER_API_KEY is not set. Add it to the project .env file "
            "or set it as an environment variable."
        )
    return api_key
