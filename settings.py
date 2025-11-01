import os
import pathlib
from typing import Final
from dotenv import load_dotenv

load_dotenv()

TOKEN: Final[str] = os.getenv("TOKEN")

BASE_DIR = pathlib.Path(__file__).resolve().parent
COGS_DIR = BASE_DIR/"cogs"
