from riotClient import getPuuid
import sqlite3
from contextlib import closing


region = "americas"
gameName = "notsokka777"
tagLine = "1221"
# url = f"https://{region}.api.riotgames.com/riot/account/v1/accounts/by-riot-id/{gameName}/{tagLine}"

puuid = getPuuid(region,gameName,tagLine)

with closing(sqlite3.connect("lol.db")) as conn:
    sql = "SELECT roleType, AVG(result), AVG(goldPerMin), AVG(dmgPerMin), AVG(killParticipation), COUNT(*) FROM individualData JOIN globalData ON individualData.matchId = globalData.matchId WHERE champion = 'Ekko' AND playerId = ? AND earlySurrender = 0 GROUP BY roleType"
    ekkoRoleCounts = conn.execute(sql, (puuid,)).fetchall()
    print(ekkoRoleCounts)



