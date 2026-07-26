import requests
import time
import tqdm
import pandas as pd
import os

HEADERS = {"User-Agent": "data get test"}

TOURNAMENTS = [
    "titled-tuesday-blitz-february-10-2026-6221327",
    "titled-tuesday-blitz-march-10-2026-6277141"
]


def get(url):
    while True:
        r = requests.get(url, headers=HEADERS)

        if r.status_code == 429:
            wait = 5
            print(f"Wait {wait} sec...")
            time.sleep(wait)
            continue

        return r.json()


games = []
players = {}

for tournament in tqdm.tqdm(TOURNAMENTS):
    t = get(f"https://api.chess.com/pub/tournament/{tournament}")

    for r in t["rounds"]:
        rd = get(r)
        groups = rd["groups"] if isinstance(rd["groups"], list) else rd["groups"].values()

        for g in groups:
            data = get(g)

            for game in data["games"]:
                games.append(pd.json_normalize(game))

                for color in ["white", "black"]:
                    user = game[color]["username"]
                    players[user] = None


games_df = pd.concat(games, ignore_index=True)

os.makedirs("data", exist_ok=True)
games_df.to_excel("data/matches.xlsx", index=False)

profiles = []
stats = []

for username in tqdm.tqdm(players):

    profile = get(f"https://api.chess.com/pub/player/{username}")
    stat = get(f"https://api.chess.com/pub/player/{username}/stats")

    p = pd.json_normalize(profile)
    s = pd.json_normalize(stat)

    profiles.append(p)
    stats.append(s)


players_df = pd.concat(profiles, ignore_index=True)
stats_df = pd.concat(stats, ignore_index=True)

os.makedirs("data", exist_ok=True)
players_df.to_excel("data/players.xlsx", index=False)
stats_df.to_excel("data/player_stats.xlsx", index=False)

print("Done")