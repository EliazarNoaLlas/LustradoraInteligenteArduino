class SensorBateria:
    """Simula el sensor de batería LiPo"""

    def __init__(self, capacidad_inicial: float = 100.0):
        self.nivel = capacidad_inicial
        self.voltaje_nominal = 7.4  # V
        self.capacidad_mah = 2500  # mAh simulados

    def obtener_nivel(self) -> dict:
        """Obtiene información de la batería"""
        voltaje_actual = self.voltaje_nominal * (self.nivel / 100.0)

        return {
            'nivel_porcentaje': self.nivel,
            'voltaje': voltaje_actual,
            'tiempo_estimado': self.nivel * 2.0,  # minutos simulados
            'estado_critico': self.nivel < 20.0
        }

    def consumir_energia(self, cantidad: float = 0.1):
        """Simula el consumo de energía"""
        self.nivel = max(0.0, self.nivel - cantidad)