# LoLMatchPipeline
## Description
LoLMatchPipeline is a data pipeline constructed in Python that pulls League of Legends match history from the Riot Games API. It then saves the raw JSON, and loads match and player stats into a relational SQLite database. It covers pagination and retries on rate limits (HTTP 429), honoring Riot's Retry-After header, and on timeouts and server errors with exponential backoff. Validation checks flag unexpected player counts per individual queue, and filter out remade games before beginning analysis. The pipeline can be rerun without duplicating data.
