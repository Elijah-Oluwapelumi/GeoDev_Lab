import geopandas as gpd
import numpy as np
import rasterio
from rasterio.mask import mask

with rasterio.open('data/raw/dem.tif') as src:
    wards = gpd.read_file('data/processed/wards.gpkg', layer='wards').to_crs(src.crs)
    means = []
    for geom in wards.geometry:
        cells, _ = mask(src, [geom], crop=True)
        cells = np.ma.masked_equal(cells, src.nodata)
        means.append(float(cells.mean()))

wards['mean_elevation'] = np.round(means, 1)
print(wards[["ward_name", "mean_elevation"]].head())

