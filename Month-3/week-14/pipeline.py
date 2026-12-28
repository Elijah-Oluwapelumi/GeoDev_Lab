""" Month 3 Pipeline : from raw data to an analysis-ready ward datasets.

Run from the root of your repository:
    uv run month-3/week-14/pipeline.py
"""
import logging
import time
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


import wards_tools as wt

# ------- The only part you edit in your own projrct -------

WARDS = Path("data/processed/wards.gpkg")
WARDS_LAYER = "wards"
FACILITIES_CSV = Path("data/raw/health_facilities.csv")
POPULATION_CSV = Path("data/raw/ward_population.csv")
DEM = Path("data/raw/dem.tif")
NDVI = Path("data/processed/ndvi.tif")
WORKING_CRS = "EPSG:32631"
REACH_M = 2000
OUT_DIR = Path("month-3/week-14/output")

# -----------------------------------------------------------------------------

OUT_DIR.mkdir(parents= True, exist_ok = True)
logging.basicConfig(
    level= logging.INFO,
    format="%(asctime)s, %(levelname)s, %(message)s",
    handlers= [
        logging.FileHandler(OUT_DIR / "pipeline.log", mode = "w"),
        logging.StreamHandler()
    ]
)
logging.getLogger("pyogrio").setLevel(logging.WARNING)
log = logging.getLogger("pipeline")

def load():
    """ Read every input and report how many row each one has """
    wards = wt.load_layer(WARDS, WARDS_LAYER) 
    facilities = wt.load_points_from_csv(FACILITIES_CSV)
    population = pd.read_csv(POPULATION_CSV)
    log.info("Loaded %d wards , %d facilities, %d populations rows",
            len(wards), len(facilities), len(population) )
    return wards, facilities, population

def prepare(wards, facilities):
    """ Put both vector layers in the working CRS with valid geometry """
    wards = wt.prepare(wards, WORKING_CRS)
    facilities = wt.prepare(facilities, WORKING_CRS)

    log.info("Reprojected everything to %s", WORKING_CRS)
    return wards, facilities


def analyse(wards, facilities, population):
    """ Add one indicator column at a time, then join the population table """
    wards["area_km2"] = (wards.area/1_000_000).round(2)
    wards = wt.count_point(wards, facilities, "ward_name", "facilities")
    wards = wt.nearest_distance_km(wards, facilities, "nearest_km")
    wards = wt.percent_beyond(wards, facilities, REACH_M, "pct_beyond_2km")
    wards = wt.zonal_mean(wards, DEM, "mean_ele_m", decimals = 1)
    wards = wt.zonal_mean(wards, NDVI, "mean_ndvi", decimals = 3)

    wards["join_key"] = wards["ward_name"].apply(wt.clean_name)
    population["join_key"] = population["ward"].apply(wt.clean_name)

    wards = wards.merge( population[["join_key", "population_2024"]], on = "join_key", how = "left" )

    matched = wards["population_2024"].notna().sum()
    if matched < len(wards):
        log.warning("population matched only %d of %d wards", matched, len(wards))

    wards = wards.drop(columns = "join_key")
    log.info("Analysis complete")

    return wards


def check(wards, facilities):
    """ Test Result againstthings that must be true, and warn if not """
    counted = wards["facilities"].sum()
    if counted != len(facilities):
        outside = len(facilities) - counted
        log.warning("%d facilities fall outside every ward", outside)
    else:
        log.info(" check pass:  all %d facilities counted once ", counted)

    pct = wards["pct_beyond_2km"]
    if ((pct < 0) | (pct > 100)).any():
        log.warning("Some percentage are outside 0 to 100")

    else: 
        log.info("Check passed: every percentage is between 0 and 100")     

      

def export(wards, facilities):
    """ Write the dataset, a table amd a map into the output folder """
    wards.to_file(OUT_DIR/"wards_indicator.gpkg", layer = "wards_indicators")
    table = wards.drop(columns = "geometry")
    table.to_csv(OUT_DIR/ "wards_indicator.csv", index = False)

    fig, ax = plt.subplots(figsize=(7,8))
    wards.plot(ax=ax, column ="pct_beyond_2km", cmap = "YlOrRd", legend = True, 
               edgecolor = "#037E8E", legend_kwds = {"label": "%  of ward beyond 2 km"})

    facilities.plot(ax = ax,  color = "#0B1f33", markersize = 10)
    ax.set_title("Health facility reach by ward")
    ax.set_axis_off()
    fig.savefig(OUT_DIR/ "facility_reach_map.png", dpi = 150, bbox_inches = "tight")
    log.info("Wrote outputs to %s", OUT_DIR)

def main():
    """ Run the five stages in order : This is the table of content """
    start = time.perf_counter()
    wards, facilities, population = load()

    wards, facilities = prepare(wards, facilities)

    wards = analyse(wards, facilities, population)
    check(wards, facilities)
    export(wards, facilities)
    log.info("pipeline finished in %.1f seconds", time.perf_counter() - start)


if __name__ == "__main__":
    main()