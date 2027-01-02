import sqlite3
from contextlib import closing


EXPECTED_PLAYERS = {
    400: 10,
    420: 10,
    430: 10,
    440: 10,
    450: 10,
    1750: 18
}


#with closing(sqlite3.connect("lol.db")) as conn:
#    rows = conn.execute("SELECT individualData.matchId, globalData.queueId, COUNT(*) FROM individualData JOIN globalData ON individualData.matchId = globalData.matchId GROUP BY individualData.matchId, globalData.queueId HAVING COUNT(*)!=10").fetchall()
#    print(rows)
#    print(len(rows))

with closing(sqlite3.connect("lol.db")) as conn:
    rows = conn.execute("SELECT individualData.matchId, globalData.queueId, COUNT(*) FROM individualData JOIN globalData ON individualData.matchId = globalData.matchId GROUP BY individualData.matchId, globalData.queueId").fetchall()
    print(rows[:5])
    print(len(rows))


problems = 0
for matchId, queueId, playerCount in rows:
    expected = EXPECTED_PLAYERS.get(queueId)
    if expected != playerCount:
        print(f"Match {matchId}, queue {queueId}: expected {expected}, got {playerCount}")
        problems += 1

if problems == 0:
    print("All checks passed!!")


with closing(sqlite3.connect("lol.db")) as conn:
    rows = conn.execute("SELECT globalData.queueId, COUNT(*) FROM individualData JOIN globalData ON individualData.matchId = globalData.matchId WHERE goldPerMin IS NULL OR dmgPerMin IS NULL OR killParticipation IS NULL GROUP BY globalData.queueId").fetchall() 
    print(rows)


with closing(sqlite3.connect("lol.db")) as conn:
    rows = conn.execute("SELECT individualData.roleType, COUNT(*) FROM individualData GROUP BY individualData.roleType").fetchall() 
    print(rows)

with closing(sqlite3.connect("lol.db")) as conn:
    rows = conn.execute("SELECT globalData.queueId, COUNT(*) FROM individualData JOIN globalData ON individualData.matchId = globalData.matchID WHERE individualData.roleType = '' GROUP BY globalData.queueId").fetchall() 
    print(rows)

with closing(sqlite3.connect("lol.db")) as conn:
    rows = conn.execute("SELECT individualData.matchId, globalData.queueId, individualData.playerId FROM individualData JOIN globalData ON individualData.matchId = globalData.matchID WHERE individualData.roleType = '' AND globalData.queueId != 1750").fetchall() 
    print(rows)

with closing(sqlite3.connect("lol.db")) as conn:
    flagged = conn.execute("SELECT COUNT(*) FROM globalData WHERE earlySurrender = 1").fetchall()
    print("flagged matches:", flagged)

with closing(sqlite3.connect("lol.db")) as conn:
    missing = conn.execute("SELECT COUNT(DISTINCT matchId) FROM individualData WHERE goldPerMin IS NULL OR dmgPerMin IS NULL OR killParticipation IS NULL").fetchall()
    print("matches with missing stats:", missing)

with closing(sqlite3.connect("lol.db")) as conn:
    both = conn.execute("SELECT COUNT(DISTINCT individualData.matchId) FROM individualData JOIN globalData ON individualData.matchId = globalData.matchId WHERE globalData.earlySurrender = 1 AND (goldPerMin IS NULL OR dmgPerMin IS NULL OR killParticipation IS NULL)").fetchall()
    print("flagged and missing stats:", both)


#if __name__ == "__main__":