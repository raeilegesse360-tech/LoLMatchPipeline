import sqlite3
from pathlib import Path
from contextlib import closing

def createTables():
    with closing(sqlite3.connect("lol.db")) as conn:
        conn.execute("PRAGMA foreign_keys = ON;")
        conn.executescript(Path("schema.sql").read_text())
        conn.commit()


if __name__ == "__main__":
    createTables()