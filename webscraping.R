
library(tidyverse)
library(rvest)


# getting data from teamrankings.com
home = read_html("https://www.teamrankings.com/ncb/teams/")
team_meta = home %>% html_elements(xpath = "body/div[3]/div[1]/div[4]/main/table/tbody/tr/td[1]/a")
team_names = html_text(team_meta)
team_links = team_meta %>% html_attr("href")


# tibble of games
all_games = NULL


## loop over each team link
for (current_link in team_links){
  print(current_link)
  
  # read in data
  team_page = read_html(paste0("https://www.teamrankings.com", current_link))
  team_name = substr(current_link, 23, nchar(current_link))
  
  # get table of games
  team_games = team_page %>% 
    html_element(xpath = "body/div[3]/div[1]/div[4]/main/table[2]") %>%
    html_table()
  
  # get links to opponent pages for matching
  opp_links = team_page %>% 
    html_elements(xpath = "body/div[3]/div[1]/div[4]/main/table[2]/tbody/tr") %>%
    html_element(xpath = "td[2]/a") %>%
    html_attr("href")
  
  opp_names = substr(opp_links, 23, nchar(opp_links))
  
  
  # deal with table table
  games = team_games %>% 
    select(Date, Opponent, Result) %>%
    mutate(Result = substr(Result,1,1),
           Team = team_name,
           Opponent = opp_names)
  
  # add to tibble of games
  all_games = rbind(all_games, games)

}

# write data to csv (note that it contains duplicate games)
write_csv(all_games, "2025_gamedata.csv")

dat = read_csv("2025_gamedata.csv")
# we can ignore games against non Div1 opponents, as the win rate is around 99%
# only include games that have been played and reorder for sanity
small_dat = dat %>% filter(!is.na(Opponent),
               Result %in% c("W", "L")) %>%
  select(c(Date, Team, Opponent, Result))

# remove duplicate games by creating unique code for each game (Date, Winner, Loser) and only keep unique values
processed = small_dat %>% mutate(Winner = case_when(Result == "W" ~ Team,
                                        Result == "L" ~ Opponent),
                     Loser = case_when(Result == "L" ~ Team,
                                        Result == "W" ~ Opponent),
                     Game_Code = paste0(Date, Winner, Loser)) %>%
  distinct(Game_Code, .keep_all = TRUE) %>% 
  select(Date, Team, Opponent, Result)

write_csv(processed, "2025_gamedata_processed.csv")
