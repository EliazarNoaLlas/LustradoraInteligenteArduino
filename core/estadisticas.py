from dataclasses import dataclass


@dataclass
class EstadisticasSimulacion:
    """Clase para almacenar estadísticas de la simulación"""
    pasos_totales: int = 0
    celdas_limpiadas: int = 0
    movimientos: int = 0
    tiempo_transcurrido: float = 0.0
    cobertura_porcentaje: float = 0.0
