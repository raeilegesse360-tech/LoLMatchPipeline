CREATE TABLE IF NOT EXISTS globalData(
matchId TEXT PRIMARY KEY,
queueId INTEGER NOT NULL,
matchDate INTEGER NOT NULL,
earlySurrender INTEGER
);

CREATE TABLE IF NOT EXISTS individualData(
    matchId TEXT NOT NULL,
    playerId TEXT NOT NULL,
    champion TEXT NOT NULL,
    roleType TEXT,
    result INTEGER NOT NULL,
    goldPerMin REAL,
    dmgPerMin REAL,
    killParticipation REAL,
    FOREIGN KEY (matchId) REFERENCES globalData,
    PRIMARY KEY(matchID,playerID) 
);
