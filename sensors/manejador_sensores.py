# sensors/manejador_sensores.py
from typing import Tuple

from core.entorno import Entorno
from sensors.sensor_color import SensorColor
from sensors.sensor_movimiento import SensorMovimiento
from sensors.sensor_bateria import SensorBateria


class ManejadorSensores:
    """
    Simula los sensores del robot real (TCS34725, sensores IR, etc.)
    """

    def __init__(self):
        self.sensor_color = SensorColor()
        self.sensor_movimiento = SensorMovimiento()
        self.sensor_bateria = SensorBateria()

    def obtener_lecturas(self, entorno: Entorno, posicion: Tuple[int, int]) -> dict:
        """Obtiene todas las lecturas de sensores"""
        return {
            'color': self.sensor_color.detectar_suciedad(entorno, posicion),
            'movimiento': self.sensor_movimiento.obtener_estado(),
            'bateria': self.sensor_bateria.obtener_nivel()
        }
