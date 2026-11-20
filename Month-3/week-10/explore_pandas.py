import pandas as pd

df = pd.read_csv('data/raw/ward_population.csv')

#print(df.head(12))
print(df['population_2024'].describe())