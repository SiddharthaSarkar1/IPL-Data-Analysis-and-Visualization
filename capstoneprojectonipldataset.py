# Loading the libraries and the dataset

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# To avoid warnings for depricated function
import warnings
warnings.filterwarnings('ignore')

df = pd.read_csv(r'/content/IPL.csv')
df.head()

df.shape

print(f"We have {df.shape[0]} rows and {df.shape[1]} columns")

df.info()

df.describe()

# To check if there is any null value available

df.isnull().sum()

# Which team won the most matches?

match_wins = df['match_winner'].value_counts()

sns.barplot(x=match_wins.values, y=match_wins.index, palette='viridis')
plt.title('Matches Won by Each Team')
plt.xlabel('Number of Wins')
plt.ylabel('Team')
plt.tight_layout()
plt.show()

# Toss decision trends

sns.countplot(x=df['toss_decision'], palette='rainbow')
plt.title('Toss Decisions')
plt.xlabel('Decision')
plt.ylabel('Count of Decisions')
plt.tight_layout()
plt.show()

# Toss winner Vs Match winner

count = df[df['toss_winner'] == df['match_winner']]['match_id'].count()

percenntage = (count * 100)/(df.shape[0])
percenntage.round(2)

# How do teaams win? (Runs Vs wicket)

sns.countplot(x=df['won_by'], palette='viridis')
plt.title("Won by")

"""## Key player performence"""

# Most Player of the match awards

count = df['player_of_the_match'].value_counts().head(10)
count

sns.barplot(x=count.values, y=count.index, palette='mako')
plt.title('Most Player of the Match Awards')
plt.xlabel('Number of Awards Won')
plt.ylabel('Player')
plt.tight_layout()
plt.show()

# 2 top scorers

high = df.groupby(['top_scorer'])['highscore'].sum().sort_values(ascending=False).head(2)

high.plot(kind='barh')

# 10 best bowling fugure

df['highest_wickets'] = df['best_bowling_figure'].apply(lambda x : x.split('--')[0])
df['highest_wickets'] = df['highest_wickets'].astype(int)

top_bowlers = df.groupby('best_bowling')['highest_wickets'].sum().sort_values(ascending=False).head(10)

top_bowlers.plot(kind='barh')

"""## Venue Analysis"""

# Most match played by venue

venue = df['venue'].value_counts()
venue

sns.barplot(y=venue.index, x=venue.values, palette='rainbow')

"""## Misc. Analysis

"""

# Who won the highest margin by run?

df[df['won_by'] == 'Runs'].sort_values(by='margin', ascending=False).head(1)[['match_winner', 'margin']]

# Which player had the highest individual score?

df[df['highscore'] == df['highscore'].max()][['top_scorer',	'highscore']]

# Which bowler had the best bowling figures?

df[df['highest_wickets'] == df['highest_wickets'].max()][['best_bowling', 'best_bowling_figure']]





