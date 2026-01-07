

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

counters = pd.read_csv("counters.csv", index_col = 0)
print(counters)

bracket = []
bracket.append(TEAM_LIST)

for round in range(6):
    round_teams = bracket[round]
    win_tracker = []
    for game in range(len(round_teams) // 2):
        team1 = round_teams[game * 2]
        team2 = round_teams[game * 2 + 1]
        count1 = counters.loc[team1, str(round)]
        count2 = counters.loc[team2, str(round)]
        if count1 >= count2:
            win_tracker.append(team1)
        else:
            win_tracker.append(team2)
    bracket.append(win_tracker)

for round in bracket:
    print(round)
    print()
