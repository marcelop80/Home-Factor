
# pip install kagglehub[pandas-datasets]
import kaggle

#kaggle.api.authenticate()

#kaggle.api.dataset_download_files("martj42/international-football-results-from-1872-to-2017", path=".", unzip=True)

import pandas as pd
df = pd.read_csv("results.csv")
#print(df.head())

#period filter
df['date'] = pd.to_datetime(df['date'])
df = df[(df['date'].dt.year >= 2000) & (df['date'].dt.year <= 2024)]

#resultado filter
def outcome(row):
    if row['home_score'] > row['away_score']:
        return "home_win"
    elif row['home_score'] < row['away_score']:
        return "away_win"
    else:
        return "draw"
    
df["result"] = df.apply(outcome, axis=1)

df['year'] = df['date'].dt.year
agg = df.groupby('year').agg(
    matches=('result','count'),
    home_wins=('result', lambda x: (x=='home_win').sum()),
    away_wins=('result', lambda x: (x=='away_win').sum()),
    draws=('result', lambda x: (x=='draw').sum())
).reset_index()

# 5) Calcular taxas
agg['home_win_rate'] = agg['home_wins'] / agg['matches']
agg['away_win_rate'] = agg['away_wins'] / agg['matches']
agg['draw_rate'] = agg['draws'] / agg['matches']

agg.to_csv("./home_advantage_by_year.csv", index=False)