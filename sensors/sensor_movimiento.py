class SensorMovimiento:
    """Simula sensores de movimiento y posición"""

    def __init__(self):
        self.velocidad = 0.0
        self.aceleracion = 0.0
        self.direccion = 0.0

    def obtener_estado(self) -> dict:
        """Obtiene el estado del movimiento"""
        return {
            'velocidad': self.velocidad,
            'aceleracion': self.aceleracion,
            'direccion': self.direccion,
            'en_movimiento': self.velocidad > 0.1
        }

    def actualizar_movimiento(self, nueva_velocidad: float, nueva_direccion: float):
        """Actualiza los parámetros de movimiento"""
        self.aceleracion = nueva_velocidad - self.velocidad
        self.velocidad = nueva_velocidad
        self.direccion = nueva_direccion