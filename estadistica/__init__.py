# __init__.py
# Archivo inicial del paquete estadistica

class EstadisticaBase:
    def __init__(self, datos):
        self.datos = datos

    def resumen(self):
        return self.datos.describe()
