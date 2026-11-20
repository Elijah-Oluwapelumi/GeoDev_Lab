import geopandas as gpd

wards = gpd.read_file('data/processed/wards.gpkg', layers = "wards")

print(wards.head(12))
print("Rows and Columns :", wards.shape)
print(wards.crs)
print(wards.total_bounds)
