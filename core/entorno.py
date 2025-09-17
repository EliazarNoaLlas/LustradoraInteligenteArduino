import numpy as np
import random
from core.enums import EstadoCelda
from typing import Tuple


class Entorno:
    """
    Clase que representa el entorno (tapete) donde se moverá el agente.
    Incluye funcionalidades avanzadas de análisis y visualización.
    """

    def __init__(self, filas: int = 4, columnas: int = 4, probabilidad_suciedad: float = 0.3):
        self.filas = filas
        self.columnas = columnas
        self.matriz = np.full((filas, columnas), EstadoCelda.LIMPIA.value, dtype=object)
        self.matriz_visitada = np.zeros((filas, columnas), dtype=bool)
        self.inicializar_entorno(probabilidad_suciedad)

    def inicializar_entorno(self, probabilidad_suciedad: float):
        """Inicializa el entorno con suciedad aleatoria"""
        for i in range(self.filas):
            for j in range(self.columnas):
                if random.random() < probabilidad_suciedad:
                    self.matriz[i, j] = EstadoCelda.SUCIA.value

    def obtener_estado_celda(self, posicion: Tuple[int, int]) -> str:
        """Obtiene el estado de una celda específica"""
        x, y = posicion
        if 0 <= x < self.filas and 0 <= y < self.columnas:
            return self.matriz[x, y]
        return None

    def limpiar_celda(self, posicion: Tuple[int, int]) -> bool:
        """Limpia una celda y retorna True si estaba sucia"""
        x, y = posicion
        if self.matriz[x, y] == EstadoCelda.SUCIA.value:
            self.matriz[x, y] = EstadoCelda.LIMPIA.value
            return True
        return False

    def marcar_visitada(self, posicion: Tuple[int, int]):
        """Marca una celda como visitada"""
        x, y = posicion
        self.matriz_visitada[x, y] = True

    def todo_limpio(self) -> bool:
        """Verifica si todas las celdas están limpias"""
        return np.all(self.matriz == EstadoCelda.LIMPIA.value)

    def obtener_celdas_sucias(self) -> int:
        """Cuenta las celdas sucias restantes"""
        return np.sum(self.matriz == EstadoCelda.SUCIA.value)

    def obtener_cobertura(self) -> float:
        """Calcula el porcentaje de cobertura (celdas visitadas)"""
        return (np.sum(self.matriz_visitada) / (self.filas * self.columnas)) * 100

