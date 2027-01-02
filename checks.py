import sqlite3
from contextlib import closing

with closing(sqlite3.connect("lol.db")) as conn:
    rows = conn.execute("SELECT matchId, COUNT(*) FROM individualData GROUP BY matchId HAVING COUNT(*)!=10").fetchall()
    print(rows)
    print(len(rows))


#if __name__ == "__main__":
