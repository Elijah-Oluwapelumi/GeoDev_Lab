import geopandas as gpd
import matplotlib.pyplot as plt

wards = gpd.read_file('data/processed/wards.gpkg', layer='wards')
facilities = gpd.read_file('data/processed/facilities.gpkg', layer='facilities')

fig, ax = plt.subplots(figsize=(7, 8))
wards.plot(ax=ax, color='#E6F2F3', edgecolor='#037E8E')
facilities.plot(ax=ax, color='red', markersize=18)
ax.set_title("Health Facilities in Ibadan North Local Government Area")
ax.set_axis_off()

fig.savefig('Month-3/week-10/ibadan_north_map.png', dpi=150, bbox_inches = "tight")