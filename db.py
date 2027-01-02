import sqlite3
from pathlib import Path
from contextlib import closing
import json


def createTables():
    with closing(sqlite3.connect("lol.db")) as conn:
        conn.execute("PRAGMA foreign_keys = ON;")
        conn.executescript(Path("schema.sql").read_text())
        conn.commit()

def jsonLoader(matchId):
    outPath = Path(f"data/{matchId}.json")
    with outPath.open("r", encoding="utf-8") as f:
        matchData = json.load(f)
    return matchData

def insertMatch(conn, matchData):
    sql = "INSERT OR IGNORE INTO globalData (matchId, queueId, matchDate, earlySurrender) VALUES (?, ?, ?, ?)"

    
    values = (matchData["metadata"]["matchId"], matchData["info"]["queueId"], matchData["info"]["gameCreation"],int(matchData["info"]["participants"][0].get("gameEndedInEarlySurrender", False)))

    conn.execute(sql, values)

def insertPlayer(conn, matchData, player):
    sql = "INSERT OR IGNORE INTO individualData (matchId, playerId, champion, roleType, result, goldPerMin, dmgPerMin, killParticipation) VALUES (?, ?, ?, ?, ?, ?, ?, ?)"
    
    values = (
        matchData["metadata"]["matchId"],
        player["puuid"],
        player["championName"],
        player["teamPosition"],
        int(player["win"]),
        player.get("challenges",{}).get("goldPerMinute"),
        player.get("challenges",{}).get("damagePerMinute"),
        player.get("challenges",{}).get("killParticipation")
    )

    conn.execute(sql,values)

def loadMatch(conn, matchData):
    insertMatch(conn,matchData)

    for player in matchData["info"]["participants"]:
        insertPlayer(conn,matchData,player)

def loadAllMatches(conn):
    for file in Path("data").glob("*.json"):
        matchData = jsonLoader(Path(file).stem)
        loadMatch(conn,matchData)
    conn.commit()

    

if __name__ == "__main__":
    createTables()
    with closing(sqlite3.connect("lol.db")) as conn:
        conn.execute("PRAGMA foreign_keys = ON;")
        loadAllMatches(conn)
        conn.commit()
        globalRows = conn.execute("SELECT COUNT(*) FROM globalData").fetchall()
        individualRows = conn.execute("SELECT COUNT(*) FROM individualData").fetchall()
        print(globalRows)
        print(individualRows)

   # print(matchData["metadata"]["matchId"])
    #print(matchData["info"]["queueId"])
    #print(matchData["info"]["gameCreation"])
    #player = matchData["info"]["participants"][0]
    #print(matchData["metadata"]["matchId"])
    #print(player["puuid"])
    #print(player["championName"])
    #print(player["teamPosition"])
    #print(player["win"])
    #print(player["challenges"]["goldPerMinute"])
    #print(player["challenges"]["damagePerMinute"])
    #print(player["challenges"]["killParticipation"])






