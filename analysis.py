import pandas as pd

# Load datasets
matches = pd.read_csv("matches.csv")
deliveries = pd.read_csv("deliveries.csv")

print(matches.head())
print(deliveries.head())

top_scorers = deliveries.groupby('batsman')['batsman_runs'].sum().sort_values(ascending=False)

print(top_scorers.head(10))

balls_faced = deliveries.groupby('batsman')['ball'].count()
runs_scored = deliveries.groupby('batsman')['batsman_runs'].sum()

strike_rate = (runs_scored / balls_faced) * 100

strike_rate = strike_rate.sort_values(ascending=False)
print(strike_rate.head(10))

total_matches = matches['team1'].value_counts() + matches['team2'].value_counts()
wins = matches['winner'].value_counts()

win_rate = (wins / total_matches) * 100
print(win_rate.sort_values(ascending=False))

deliveries = deliveries.merge(matches[['id', 'season']], left_on='match_id', right_on='id')

season_runs = deliveries.groupby(['season', 'batsman'])['batsman_runs'].sum().reset_index()

print(season_runs.head())

import matplotlib.pyplot as plt

top10 = top_scorers.head(10)

plt.figure()
top10.plot(kind='bar')
plt.title("Top 10 Run Scorers")
plt.xlabel("Player")
plt.ylabel("Runs")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

top_strike = strike_rate[top10.index]

plt.figure()
top_strike.plot(kind='bar')
plt.title("Strike Rate of Top 10 Scorers")
plt.xlabel("Player")
plt.ylabel("Strike Rate")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

player_name = "V Kohli"

kohli_season = season_runs[season_runs['batsman'] == player_name]

plt.figure()
plt.plot(kohli_season['season'], kohli_season['batsman_runs'], marker='o')
plt.title(f"{player_name} Runs Per Season")
plt.xlabel("Season")
plt.ylabel("Runs")
plt.grid()
plt.show()

top_scorers.to_csv("top_scorers.csv")
strike_rate.to_csv("strike_rates.csv")
win_rate.to_csv("team_win_rates.csv")

