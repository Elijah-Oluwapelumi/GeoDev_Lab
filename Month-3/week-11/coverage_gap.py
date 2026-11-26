import geopandas as gpd
import matplotlib.pyplot as plt 


wards = gpd.read_file('data/processed/wards.gpkg', layer='wards').to_crs(epsg = 32631)

facilities = gpd.read_file('data/processed/facilities.gpkg', layer='facilities').to_crs(epsg = 32631)


# My own independent Logic of how to define spatial overlay

wards["area_km2"] = wards.area / 1000000


reach = facilities[["geometry"]].copy()
reach["geometry"] = reach.buffer(2000)
reach = reach.dissolve()

uncovered = gpd.overlay(wards, reach, how = 'difference')
uncovered["uncovered_km2"] = uncovered.area / 1000000

gaps = uncovered[['ward_name', 'uncovered_km2']]

result = wards.merge(gaps, on = "ward_name", how = "left" )
result["uncovered_km2"] = result["uncovered_km2"].fillna(0)
share = result["uncovered_km2"]/ result["area_km2"] * 100
result["uncovered_pct"] = share.round(1)
print(result[["ward_name", "area_km2", "uncovered_km2", "uncovered_pct"]])


# fig, ax = plt.subplots(figsize=(7, 8))
# uncovered.plot(ax=ax, color='#E6F2F3', edgecolor='#037E8E')
# # facilities.plot(ax=ax, color='red', markersize=18)
# # reach.plot(ax=ax, color='lightblue')

# fig.savefig('Month-3/week-11/uncovered_view', dpi=150, bbox_inches = "tight")