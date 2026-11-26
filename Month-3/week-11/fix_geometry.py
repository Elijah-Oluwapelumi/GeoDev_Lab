import geopandas as gpd
from shapely.geometry import Polygon
from shapely.validation import explain_validity

bowtie = Polygon([(0, 0), (2, 2), (2, 0), (0, 2), (0, 0)])
print("valid :", bowtie.is_valid)
print("why :", validity := explain_validity(bowtie))