import pandas as pd
import geopandas as gpd

wards = gpd.read_file('data/processed/wards.gpkg', layer='wards') 
pop = pd.read_csv('data/raw/ward_population.csv')

# first_merge = wards.merge(pop, left_on='ward_name', right_on='ward', how='left')
# print(first_merge.head(12))
# matched = first_merge['population_2024'].notna().sum()
# print("Matched Wards:", matched,  "of", len(wards), "wards")
# print(wards)
# print(pop)

# Define a function to clean the data

def clean_name(name):
    return name.strip().upper().replace('-', ' ')

wards["join_key"] = wards["ward_name"].apply(clean_name)
pop["join_key"] = pop["ward"].apply(clean_name)

joined = wards.merge(pop, left_on='join_key', right_on='join_key', how='left')
 
print(joined.head(12))
print("Matched Wards:", joined['population_2024'].notna().sum(),  "of", len(wards), "wards")
 

