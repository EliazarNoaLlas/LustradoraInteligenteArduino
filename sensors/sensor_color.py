# sensors/sensor_color.py
import random
from typing import Tuple

from core.entorno import Entorno
from core.enums import EstadoCelda


class SensorColor:
    """Simula el sensor TCS34725 RGB I2C"""

    def detectar_suciedad(self, entorno: Entorno, posicion: Tuple[int, int]) -> dict:
        """Simula la detección de color/suciedad"""
        estado = entorno.obtener_estado_celda(posicion)

        if estado == EstadoCelda.SUCIA.value:
            # Valores RGB simulados para superficie sucia (marrón/negro)
            return {
                'r': random.randint(30, 60),
                'g': random.randint(20, 40),
                'b': random.randint(15, 30),
                'limpio': False,
                'confianza': random.uniform(0.85, 0.98),
                'activo': True
            }
        else:
            # Valores RGB simulados para superficie limpia (blanco/claro)
            return {
                'r': random.randint(200, 255),
                'g': random.randint(200, 255),
                'b': random.randint(200, 255),
                'limpio': True,
                'confianza': random.uniform(0.90, 0.99)
            }
