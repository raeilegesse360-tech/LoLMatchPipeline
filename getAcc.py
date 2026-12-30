import os
from dotenv import load_dotenv
import requests

load_dotenv()

buffEkko = os.getenv("BUFF_EKKO")
if not buffEkko:
    raise ValueError("BUFF_EKKO not found in .env file!")

region = "americas"
gameName = "notsokka777"
tagLine = "1221"
url = f"https://{region}.api.riotgames.com/riot/account/v1/accounts/by-riot-id/{gameName}/{tagLine}"

response = requests.get(url, headers={"X-Riot-Token": buffEkko}, timeout=10)
response.raise_for_status()

#print(response.status_code)
#print(response.json())

data = response.json()
puuid = data["puuid"]
print(len(puuid))
