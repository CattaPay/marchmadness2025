

## simulating the bracket


TEAM_LIST = ["auburn-tigers",
        "alabama-st-hornets",
        "louisville-cardinals",
        "creighton-bluejays",
        "michigan-wolverines",
        "uc-san-diego-tritons",
        "texas-am-aggies",
        "yale-bulldogs",
        "mississippi-rebels",
        "san-diego-st-aztecs",####
        "iowa-state-cyclones",
        "lipscomb-bisons",
        "marquette-golden-eagles",
        "new-mexico-lobos",
        "michigan-st-spartans",
        "bryant-bulldogs",
        "florida-gators",
        "norfolk-state-spartans",
        "connecticut-huskies",
        "oklahoma-sooners",
        "memphis-tigers",
        "colorado-st-rams",
        "maryland-terrapins",
        "grand-canyon-lopes",
        "missouri-tigers",
        "drake-bulldogs",
        "texas-tech-red-raiders",
        "unc-wilmington-seahawks",
        "kansas-jayhawks",
        "arkansas-razorbacks",
        "st-johns-red-storm",
        "nebraska-omaha-mavericks",
        "duke-blue-devils",
        "mount-st-marys-mountaineers",
        "mississippi-state-bulldogs",
        "baylor-bears",
        "oregon-ducks",
        "liberty-flames",
        "arizona-wildcats",
        "akron-zips",
        "brigham-young-cougars",
        "vcu-rams",
        "wisconsin-badgers",
        "montana-grizzlies",
        "saint-marys-gaels",
        "vanderbilt-commodores",
        "alabama-crimson-tide",
        "robert-morris-colonials",
        "houston-cougars",
        "siu-edwardsville-cougars",
        "gonzaga-bulldogs",
        "georgia-bulldogs",
        "clemson-tigers",
        "mcneese-st-cowboys",
        "purdue-boilermakers",
        "high-point-panthers",
        "illinois-fighting-illini",
        "xavier-musketeers", 
        "kentucky-wildcats",
        "troy-trojans",
        "ucla-bruins",
        "utah-st-aggies",
        "tennessee-volunteers",
        "wofford-terriers"]


import pandas as pd
from math import exp
import random


# get ratings and phi
ratings = pd.read_csv("modelfitparams.csv", index_col = 0)
phi = ratings.loc["Phi", "Mean"]

# initialize counters
counters = []
for round in range(6):
    counter = dict()
    for team in TEAM_LIST:
        counter[team] = 0
    counters.append(counter)

K = 100000
for sim in range(K):
    if (sim+1) % 1000 == 0:
        print(sim+1)
    # restart tracker
    tracker = []
    tracker.append(TEAM_LIST)

    ## simulate tournament
    for round in range(6):
        round_teams = tracker[round]
        win_tracker = []
        for game in range(len(round_teams) // 2):
            team1 = round_teams[game * 2]
            team2 = round_teams[game * 2 + 1]
            r1 = ratings.loc[team1, "Mean"]
            r2 = ratings.loc[team2, "Mean"]
            diff = abs(r1 - r2)
            p_win = 1 / (1 + exp(-diff**phi))
            p1 = p_win if r1 > r2 else 1-p_win
            if (random.random() < p1):
                win_tracker.append(team1)
            else:
                win_tracker.append(team2)
        tracker.append(win_tracker)

    # evaluate tracker
    for round in range(6):
        for team in tracker[round+1]:
            counters[round][team] += 1

# output counters to csv

dat = pd.DataFrame.from_dict(counters, orient='columns').T.to_csv("counters.csv")

# for counter in counters:
#     print(counter)
#     print("\n")

