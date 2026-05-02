from osgeo import gdal
import numpy as np
from matplotlib import pyplot as plt

corrected = QgsProject.instance().mapLayersByName("correctednew")[0]
correctedPath = corrected.source()
correctedDs = gdal.Open(correctedPath)
corrected_red_band = correctedDs.GetRasterBand(3).ReadAsArray().astype(np.float32)
corrected_green_band = correctedDs.GetRasterBand(2).ReadAsArray().astype(np.float32)
corrected_blue_band = correctedDs.GetRasterBand(1).ReadAsArray().astype(np.float32)

uncorrected = QgsProject.instance().mapLayersByName("uncorrected")[0]
uncorrectedPath = uncorrected.source()
uncorrectedDs = gdal.Open(uncorrectedPath)
uncorrected_red_band = uncorrectedDs.GetRasterBand(3).ReadAsArray().astype(np.float32)
uncorrected_green_band = uncorrectedDs.GetRasterBand(2).ReadAsArray().astype(np.float32)
uncorrected_blue_band = uncorrectedDs.GetRasterBand(1).ReadAsArray().astype(np.float32)

cr = corrected_red_band.mean()
cg = corrected_green_band.mean()
cb = corrected_blue_band.mean()

ur = uncorrected_red_band.mean()
ug = uncorrected_green_band.mean()
ub = uncorrected_blue_band.mean()

plt.plot(["blue", "green", "red"], [cb, cg, cr], label="L2A")
plt.plot(["blue", "green", "red"], [ub, ug, ur], label="L1C")
plt.legend()

plt.show()
del(plt)