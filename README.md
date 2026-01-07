
March Madness is the final NCAA Division I basketball tournament.
It consists of the top 68 teams competing in a single-elimination bracket format. Predicting the results of the tournament is a common pastime, with millions of brackets each year being filled out by
basketball fans and statisticians alike.
This project was my submission for the SFU sports analytics club March Madness 2025 competition. 
My predictions scored 1430 of a possible 1920 points, scoring in the 93rd percentile of ESPN predictions and winning top prizes for both accuracy and methodology. 

## Model
In this project, I used a modified Bayesian logistic regression on latent team ratings, with an estimated parameter $\varphi$ controlling the scale of relative relationships between teams. 
Given two teams $i$ and $j$, with ratings $r_i$ and $r_j$, the probability of 
team $i$ beating team $j$ is denoted by $p_{ij}$, defined as follows:

```math
p_{ij} = \frac{1}{(1 + \exp[\text{sign}(r_j - r_i)|r_j - r_i|^ \varphi]) }
```
Where $\text{sign}(x) = x$ for $x \geq 0$, $\text{sign}(x) = -x$ for $x < 0$.

For $\varphi = 1$, this simplifies to a standard logistic regression on team ratings. It can also be recognized as a scaled version of the expected score under the ELO rating system. 
However, for $\varphi \neq 1$, the scaling factor has an interesting effect on the model. 

Consider a scenario with 3 teams (A, B, and C) with ratings such that team A has $p$:1 odds of beating team B and team B has $q$:1 odds of beating team C. When $\varphi = 1$, team A has $pq$:1 odds of beating team C. 
For $\varphi > 0$, team A has $(pq)^\varphi : 1$ odds of beating team C. The inclusion of $\varphi$ in the model allows for more flexible relationships between teams. 
$\varphi > 1$ describes a model in which strong teams rarely lose against weaker teams relative to a traditional ELO system. 
Conversely, $1 > \varphi > 0$ describes a model in which strong teams lose more ofter against weaker teams. 
Estimating $\varphi$ allows the model to fit either of these cases to any degree suggested by the data. 


## Files
webscraping.R - Scrapes data from https://www.teamrankings.com (may be out of date)

logisticmodel.txt - Specifies model shown below in JAGS

modelfitting.R - Fits model

simulatingbrackets.py - Simulates March Madness 2025 bracket to determine teams that are likely to be successful

selectingbracket.py - Prints the best team for each matchup in the bracket


