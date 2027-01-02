import sqlite3
from contextlib import closing

with closing(sqlite3.connect("lol.db")) as conn:
    rows = conn.execute("SELECT individualData.matchId, globalData.queueId, COUNT(*) FROM individualData JOIN globalData ON individualData.matchId = globalData.matchId GROUP BY individualData.matchId, globalData.queueId HAVING COUNT(*)!=10").fetchall()
    print(rows)
    print(len(rows))


#if __name__ == "__main__":