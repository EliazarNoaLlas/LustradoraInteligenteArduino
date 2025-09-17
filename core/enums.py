from enum import Enum


class EstadoCelda(Enum):
    """Enumeración para los estados de las celdas"""
    LIMPIA = "✨"
    SUCIA = "💩"


class AccionAgente(Enum):
    """Enumeración para las acciones del agente"""
    LIMPIAR = "limpiar"
    MOVER = "mover"
    EXPLORAR = "explorar"


class AlgoritmoNavegacion(Enum):
    """Algoritmos de navegación disponibles"""
    ALEATORIO = "Random Walk"
    ZIGZAG = "Zig-Zag Sweep"
    ESPIRAL = "Espiral"
    SEGUIR_PARED = "Wall Following"
