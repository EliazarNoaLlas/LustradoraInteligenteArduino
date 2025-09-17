import random
import time

class MotorLimpieza:
    """Simula el servomotor MG996R para limpieza"""

    def __init__(self):
        self.activo = False
        self.intensidad = 0.0
        self.tiempo_limpieza = 2.0  # segundos

    def activar(self, intensidad: float = 1.0) -> bool:
        """Activa el mecanismo de limpieza"""
        self.activo = True
        self.intensidad = intensidad

        # Simular tiempo de limpieza
        time.sleep(0.1)  # Simulación rápida

        self.activo = False
        return True

    def obtener_estado(self) -> dict:
        """Obtiene el estado del motor de limpieza"""
        return {
            'activo': self.activo,
            'intensidad': self.intensidad,
            'temperatura': random.uniform(25.0, 45.0)  # °C simulada
        }
