from osgeo import gdal
import numpy as np

red_layer = QgsProject.instance().mapLayersByName("T33UVV_20230622T100601_B04_10m")[0]
nir_layer = QgsProject.instance().mapLayersByName("T33UVV_20230622T100601_B08_10m")[0]

red_path = red_layer.source()
nir_path = nir_layer.source()

red_ds = gdal.Open(red_path)
red_band = red_ds.GetRasterBand(1)

nir_ds = gdal.Open(nir_path)
nir_band = nir_ds.GetRasterBand(1)

red_arr = red_band.ReadAsArray().astype(np.float32)
nir_arr = nir_band.ReadAsArray().astype(np.float32)


ndvi = ((nir_arr - red_arr)/(nir_arr + red_arr)).astype(np.float32)
ndvi = np.clip(ndvi, -1, 1)

# Output erzeugen
driver = gdal.GetDriverByName("GTiff")
out = driver.Create(
    "/tmp/ndvi.tif",
    ds.RasterXSize,
    ds.RasterYSize,
    1,
    gdal.GDT_Float32
)

out.SetGeoTransform(ds.GetGeoTransform())
out.SetProjection(ds.GetProjection())

out.GetRasterBand(1).WriteArray(ndvi)
out.FlushCache()

# in QGIS laden
QgsProject.instance().addMapLayer(QgsRasterLayer("/tmp/ndvi.tif", "ndvi"))
print(ndvi.min(), ndvi.max())