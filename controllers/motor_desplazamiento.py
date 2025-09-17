import random
from typing import Tuple


class MotorDesplazamiento:
    """Simula el motor paso a paso NEMA17"""

    def __init__(self):
        self.posicion_actual = (0, 0)
        self.pasos_por_celda = 200  # pasos simulados por celda
        self.velocidad_rpm = 60

    def mover_a(self, destino: Tuple[int, int]) -> bool:
        """Mueve el motor a una posición destino"""
        self.posicion_actual = destino
        return True

    def obtener_estado(self) -> dict:
        """Obtiene el estado del motor de desplazamiento"""
        return {
            'posicion': self.posicion_actual,
            'velocidad_rpm': self.velocidad_rpm,
            'pasos_realizados': random.randint(0, self.pasos_por_celda),
            'temperatura': random.uniform(30.0, 50.0)
        }