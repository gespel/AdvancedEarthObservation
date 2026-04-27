layer = QgsProject.instance().mapLayersByName("corrected")[0]
provider = layer.dataProvider()

extent = layer.extent()
cols = layer.width()
rows = layer.height()

# Beispiel Pixelkoordinaten
col = 100
row = 200

# Rastergeometrie holen
block = provider.block(1, extent, cols, rows)

value = block.value(row, col)
print(value)