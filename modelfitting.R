## fitting JAGS model

# each team is assigned a rating R_j ~ N(0, sigma^2)
# result of game i between team A and B is a draw from a Bernouilli(p_i) distribution
# where p_i = (inv-logit(R_A - R_B))^phi
# and phi ~ Gamma(alpha, beta)

library(rjags)
library(tidyverse)

dat = read_csv("2025_gamedata_processed.csv")

# first try without phi


# convert team and opponent to indices
# convert result to 1 or 0
all_teams = unique(c(dat$Team, dat$Opponent))



processed = dat %>% mutate(Team_Code = match(Team, all_teams),
               Opp_Code = match(Opponent, all_teams),
               Result_Code = as.integer(Result == "W"))

#processed = processed[1:1000,]

# model parameters
# A is a vector of team1
# B is a vector of team2
# S is a vector of results
# sigma is the standard deviation of ratings
# N is the number of games
# M is the number of teams
# alpha, beta are parameters for gamma dist

model_data = list("A" = processed$Team_Code,
                  "B" = processed$Opp_Code,
                  "S" = processed$Result_Code,
                  "sigma" = 3,
                  "M" = length(all_teams),
                  "N" = length(processed$Team_Code),
                  "alpha" = 2,
                  "beta" = 1)

model = jags.model("logisticmodel.txt", data = model_data, n.chains = 4)

update(model, n.iter = 2000) # burn in
samples <- coda.samples(model, variable.names=c("R", "phi"), n.iter = 2000)
summ = summary(samples)
summ$statistics[365,]

params = as_tibble(cbind(c(all_teams, "Phi"), as_tibble(summ$statistics[1:365,]))) %>% 
  rename("TS_SE" = `Time-series SE`,
         "Naive_SE" = `Naive SE`,
         "Params" = `c(all_teams, "Phi")`)

params %>% write_csv("modelfitparams.csv")

params %>% arrange(Mean)




all_teams

team1 = "utah-st-aggies"
team2 = "unlv-rebels"

phi = summ$statistics[365,1]

1/(1+exp(abs(params[params$all_teams == team1,]$Mean - params[params$all_teams == team2,]$Mean)^phi))
west-georgia-wolves

params$Params
hist(params$Mean)

bruh = samples[[1]]

bruh[1:20,]
