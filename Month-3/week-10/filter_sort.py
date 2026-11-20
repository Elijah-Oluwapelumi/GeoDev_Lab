import pandas as pd

df = pd.read_csv('data/raw/ward_population.csv')

big = df[df['population_2024'] > 35000]

#print(big)
#print("Ward over 35,000 population:", len(big))


rank = df.sort_values(by='population_2024', ascending=False)
#print(rank.head(12))

df['population_thousand'] = df['population_2024'] / 1000
#print(df[['ward', 'population_2024', 'population_thousand']].sort_values(by='population_thousand', ascending=False).head(12))

print("Total Population:", df['population_2024'].sum())