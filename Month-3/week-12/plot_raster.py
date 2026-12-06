import matplotlib.pyplot as plt

import rasterio

with rasterio.open("data/processed/ndvi.tif") as src:
    ndvi = src.read(1, masked=True)

fig, ax = plt.subplots(figsize=(7, 8))
image = ax.imshow(ndvi, cmap="RdYlGn", vmin=-0.2, vmax=1)
fig.colorbar(image, ax=ax, label="NDVI")
ax.set_title("Vegetation Index Ibadan North")
ax.set_axis_off()
fig.savefig("Month-3/week-12/ndvi.png", dpi=150, bbox_inches="tight")
print("Saved NDVI Map")
