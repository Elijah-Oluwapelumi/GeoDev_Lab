import rasterio

with rasterio.open('data/raw/dem.tif') as src:
    print("width & height :", src.width, "x", src.height)
    print("Band :", src.count)
    print("Data type :", src.dtypes)
    print("CRS :", src.crs)
    print("Pixel Size :", src.res)
    print("Boundary :", src.bounds)
    print("NoData :", src.nodata)
    print("Band :", src.count)
    print("Transform :")
    print(src.transform) 

