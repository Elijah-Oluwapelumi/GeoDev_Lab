import rasterio 

with rasterio.open('data/raw/dem.tif') as src:
    x,y = src.xy(0,0)

    print("Center of Top left pixel :", round(x, 1), round(y, 1))

    row, col = src.index(596817.3, 824996.3)
    print("That location is row :", row, "is in col :", col)
