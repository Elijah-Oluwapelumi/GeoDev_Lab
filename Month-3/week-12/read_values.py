import rasterio
import numpy as np

with rasterio.open('data/raw/dem.tif') as src:
    elevation = src.read(1)  # Read the first band (elevation data)
    print("Array shape :", elevation.shape)
    print("Smallest value :", elevation.min())
    print("Largest value :", elevation.max())   

    elevation = src.read(1, masked = True)
    print("Smallest real value :", round(float(elevation.min()), 1))
    print("Largest real value :", round(float(elevation.max()), 1))
    print("mean value :", round(float(elevation.mean()), 1))
    print("no data cell :", int(elevation.mask.sum()))