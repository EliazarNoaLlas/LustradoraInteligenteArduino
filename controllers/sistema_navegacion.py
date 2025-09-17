import time
from typing import Tuple, List


class SistemaNavegacion:
    """Sistema de navegación y mapeo del entorno"""

    def __init__(self):
        self.mapa_interno = {}
        self.ruta_planificada = []
        self.posicion_objetivo = None

    def actualizar_mapa(self, posicion: Tuple[int, int], estado: str):
        """Actualiza el mapa interno del robot"""
        self.mapa_interno[posicion] = {
            'estado': estado,
            'timestamp': time.time(),
            'visitado': True
        }

    def planificar_ruta(self, origen: Tuple[int, int], destino: Tuple[int, int]) -> List[Tuple[int, int]]:
        """Planifica una ruta básica entre dos puntos"""
        # Implementación simple: línea recta
        ruta = []
        x1, y1 = origen
        x2, y2 = destino

        # Movimiento horizontal primero, luego vertical
        while x1 != x2:
            x1 += 1 if x2 > x1 else -1
            ruta.append((x1, y1))

        while y1 != y2:
            y1 += 1 if y2 > y1 else -1
            ruta.append((x1, y1))

        return ruta
