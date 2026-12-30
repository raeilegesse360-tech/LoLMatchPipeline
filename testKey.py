import os
from dotenv import load_dotenv

load_dotenv()

buffEkko = os.getenv("BUFF_EKKO")
if not buffEkko:
    raise ValueError("BUFF_EKKO not found in .env file!")


