# Docstring

""" Convert Every Facility CSV in a folder into a Geopackage of point.

Run from the root of your repository:
    uv run Month-3/week-13/batch.convert.py

"""
# imports
import logging
import time
from pathlib import Path
from tracemalloc import start

import geopandas as gpd
import pandas as pd

# Settings (Constant)
input_folder = Path("data/raw/lga_facilities")
output_folder = Path("data/processed/lga_point")
summary_file = Path("Month-3/week-13/batch_summary.csv")
log_file = Path("Month-3/week-13/batch_run.log")
working_crs = "EPSG:32631"
overwrite = False

# logging

logging.basicConfig(
    level = logging.INFO,
    format = "%(asctime)s %(levelname)s %(message)s",
    handlers = [logging.FileHandler(log_file), logging.StreamHandler()]

)
logging.getLogger("pyproj").setLevel

# CSV_to_point (Without_the_rename_line)
def csv_to_point(csv_path):
    table = pd.read_csv(csv_path)
    missing = {"latitude", "longitude"} - set(table.columns)
    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")
    point = gpd.GeoDataFrame(
        table,
        geometry=gpd.points_from_xy(table.longitude, table.latitude),
        crs="EPSG:4326",
    )

    return point.to_crs(working_crs)

# processed one
def process_one(csv_path):
    output_path = output_folder / f"{csv_path.stem}.gpkg"
    if output_path.exists() and not overwrite:
        logging.info("Skipping %s, output already exists)", csv_path.name)
        print(f"Skipping {csv_path.name} (already exists)")
        return{"file": csv_path.name, "status": "skipped", "points": None}
    point = csv_to_point(csv_path)
    point.to_file(output_path, layer="facilities", driver="GPKG")
    logging.info("converted %s: %d points", csv_path.name, len(point))
    return{"file": csv_path.name, "status": "converted", "points": len(point)}

# Main No try

def main():
    start = time.perf_counter()
    output_folder.mkdir(parents=True, exist_ok=True)
    results = []
    for csv_path in sorted(input_folder.glob("*.csv")):
        try:
            results.append(process_one(csv_path))
        except Exception as error:
            logging.error("Failed on %s: %s", csv_path.name, error )
            results.append(
                {"file": csv_path.name, "status": "skipped", "points": None}
                )

    summary = pd.DataFrame(results)
    summary["points"] = summary["points"].astype('Int64')    
    summary.to_csv(summary_file, index =False)  
    elapsed = time.perf_counter() - start
    logging.info("Finished %d files in %.1f seconds", len(results), elapsed) 
    print(summary)
# Entry Point

if __name__ == "__main__":
    main()




