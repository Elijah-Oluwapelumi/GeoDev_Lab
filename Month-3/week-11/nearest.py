import geopandas as gpd
import matplotlib.pyplot as plt 


wards = gpd.read_file('data/processed/wards.gpkg', layer='wards').to_crs(epsg = 32631)

facilities = gpd.read_file('data/processed/facilities.gpkg', layer='facilities').to_crs(epsg = 32631)

centres = wards[["ward_name", "geometry"]].copy()

centres["geometry"] = centres.centroid
nearest = gpd.sjoin_nearest(centres, facilities[["name", "geometry"]], how = "left", distance_col = "distance_m")

nearest["distance_km"] = (nearest["distance_m"] / 1000).round(2)

print(nearest[["ward_name", "name", "distance_km"]])


# fig, ax = plt.subplots(figsize=(7, 8))
# wards.plot(ax=ax, color='#E6F2F3', edgecolor='#037E8E') 
# centres.plot(ax=ax, color='lightgray', edgecolor='black')
# facilities.plot(ax=ax, color='red', markersize=18)
# fig.savefig('Month-3/week-11/nearest_view.png', dpi=150, bbox_inches = "tight")