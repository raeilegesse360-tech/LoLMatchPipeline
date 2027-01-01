import os
from dotenv import load_dotenv
from urllib.parse import quote
import requests
import json
from pathlib import Path
import time

load_dotenv()

MAX_ATTEMPTS = 3
PAGE_TURN = 100

buffEkko = os.getenv("BUFF_EKKO")
if not buffEkko:
    raise ValueError("BUFF_EKKO not found in .env file!")

QUEUE_LABELS = {
    400: "Normal Draft",
    420: "Ranked Solo/Duo",
    430: "Normal Blind",
    440: "Ranked Flex",
    450: "ARAM",
}
QUEUES_TO_PULL = [400,420,430,440]

def getPuuid(region, gameName, tagLine):
    """Takes Account Name and Tagline, Returns PUUID."""
    gameNameQ = quote(gameName)
    tagLineQ = quote(str(tagLine))
    url = f"https://{region}.api.riotgames.com/riot/account/v1/accounts/by-riot-id/{gameNameQ}/{tagLineQ}"

    response = riotGet(url)
    return response.json()["puuid"]

def getMatchIds(region, puuid, queue, start, count):
    """Takes PUUID and Returns a List of Match Id(s)."""
    url = f"https://{region}.api.riotgames.com/lol/match/v5/matches/by-puuid/{puuid}/ids"
    params = {"count": count,
              "queue": queue,
              "start": start
              }
    response = riotGet(url, params)
    return response.json()

def getMatch(region, matchId):
    """Takes Match ID and Returns Individual Match Data."""
    url = f"https://{region}.api.riotgames.com/lol/match/v5/matches/{matchId}"
    
    response = riotGet(url)
    return response.json()

def summarizeMatch(matchData, puuid):
    info = matchData["info"]
    queue_id = info.get("queueId")
    queue_name = QUEUE_LABELS.get(queue_id, f"Queue {queue_id}")
    player = next(
        (p for p in info["participants"] if p["puuid"] == puuid),
        None,
    )
    champ = player["championName"] if player else "Unknown"
    teamPosition = player.get("teamPosition") if player else "Unknown"
    return f"{champ} — {queue_name} - {teamPosition}"

def pickMatch(region, puuid, matchIds):
    if not matchIds:
        raise ValueError("No match IDs found.")

    loaded = []
    for i, match_id in enumerate(matchIds, start=1):
        data = getMatch(region, match_id)
        summary = summarizeMatch(data, puuid)
        loaded.append((match_id, data))
        print(f"{i}. {match_id} | {summary}")

    while True:
        choice = input(
            f"Pick a match (1-{len(loaded)}, Enter for 1): "
        ).strip()
        if choice == "":
            return loaded[0]
        if choice.isdigit() and 1 <= int(choice) <= len(loaded):
            return loaded[int(choice) - 1]
        print("Invalid choice. Enter a listed number or press Enter.")

def saveMatch(matchId, matchData):
    outPath = Path(f"data/{matchId}.json")
    outPath.parent.mkdir(parents=True, exist_ok=True)

    with outPath.open("w", encoding="utf-8") as f:
        json.dump(matchData, f, indent=2)
    return outPath

def riotGet(url, params=None):
    for attempt in range(MAX_ATTEMPTS):
        try:
            response = requests.get(url, headers={"X-Riot-Token": buffEkko}, params=params, timeout=10)
        except requests.exceptions.Timeout:
            time.sleep(2 ** attempt)
            continue
        if response.status_code == 429:
            retryTime = response.headers.get("Retry-After", 10)
            time.sleep(int(retryTime))
            continue
        if 500 <= response.status_code < 600:
            time.sleep(2**attempt)
            continue
        response.raise_for_status()
        return response
    raise RuntimeError(f"ERROR: Could not Load {url} after {MAX_ATTEMPTS} tries.")

def getAllMatchIds(region,puuid,queue):
    start = 0
    allIds = []
    while True:
        matchSet = getMatchIds(region, puuid,queue,start=start,count=PAGE_TURN)
        if not matchSet:
            break
        start += PAGE_TURN
        allIds += matchSet
    return allIds

def saveAllMatches(region,allIds):
    directory = Path("data")
    directory.mkdir(parents=True, exist_ok=True)

    for match_id in allIds:
        file_path = directory / f"{match_id}.json"
        if file_path.exists():
            continue
        curMatch = getMatch(region, match_id)
        saveMatch(match_id, curMatch)
        print(f"Match {match_id} - Saved!")  
            
def ingestQueues(region,puuid):
    for queue in QUEUES_TO_PULL:
        allMatches = getAllMatchIds(region,puuid,queue)
        queueName = QUEUE_LABELS.get(queue)
        print(f"{queueName} - {len(allMatches)} Games found.")
        saveAllMatches(region, allMatches)
    
        

if __name__ == "__main__":
    region = "americas"
    puuid = getPuuid(region, "notsokka777", "1221")
    ingestQueues(region,puuid)
    #sdMatches = getAllMatchIds(region, puuid, 420)
    #draftMatches = getAllMatchIds(region,puuid,400)
    #blindMatches = getAllMatchIds(region,puuid,430)
    #match_ids = getMatchIds(region, puuid,queue=420,start=0,count=100)
    #selected_id, matchData = pickMatch(region, puuid, match_ids)
    #savedPath = saveMatch(selected_id, matchData)
    #saveAllMatches(region, sdMatches)
    #print(savedPath.stat().st_size)
    #print(f"Picked {selected_id}")
    #print(f"Solo/Duo: {len(sdMatches)}, Normal Draft: {len(draftMatches)}, Normal Blind: {len(blindMatches)}")
