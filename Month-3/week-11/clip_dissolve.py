import geopandas as gpd
import matplotlib.pyplot as plt

wards = gpd.read_file('data/processed/wards.gpkg', layer='wards').to_crs(epsg = 32631)
roads = gpd.read_file('data/processed/roads.gpkg', layer='roads').to_crs(epsg = 32631)

agodi = wards[wards["ward_name"] == "Agodi"]

agodi_roads = gpd.clip(roads, agodi)

print("Total roads in Agodi ward:", len(agodi_roads))
print("Road length in Agodi ward (km):", round(agodi_roads.length.sum() / 1000, 2), "Km")

#merging wards into lgas

lgas = wards.dissolve(by = "lga_name")
print(lgas.reset_index()[["lga_name"]].head(3))
print("LGA Area :", round(lgas.area.iloc[0] / 1000000, 1), "km2")

# fig, ax = plt.subplots(figsize=(7, 8))
# agodi.plot(ax=ax, color='#E6F2F3', edgecolor='#037E8E')
# agodi_roads.plot(ax=ax, color='red', linewidth=1)

# fig.savefig('Month-3/week-11/agodi_roads', dpi=150, bbox_inches = "tight")