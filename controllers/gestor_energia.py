from sensors.sensor_bateria import SensorBateria


class GestorEnergia:
    """
    Sistema de gestión energética y optimización del consumo
    """

    def __init__(self):
        self.sensor_bateria = SensorBateria()
        self.modo_ahorro = False
        self.perfil_consumo = {
            'movimiento': 0.5,  # % por movimiento
            'limpieza': 0.3,  # % por limpieza
            'sensores': 0.1,  # % por ciclo de sensores
            'comunicacion': 0.05  # % por transmisión
        }

    def optimizar_consumo(self, accion: str) -> dict:
        """Optimiza el consumo energético según la acción"""
        consumo = self.perfil_consumo.get(accion, 0.1)

        if self.modo_ahorro:
            consumo *= 0.7  # Reducir consumo en modo ahorro

        self.sensor_bateria.consumir_energia(consumo)

        return {
            'consumo_accion': consumo,
            'nivel_bateria': self.sensor_bateria.obtener_nivel(),
            'modo_ahorro': self.modo_ahorro
        }

    def activar_modo_ahorro(self):
        """Activa el modo de ahorro energético"""
        self.modo_ahorro = True

    def desactivar_modo_ahorro(self):
        """Desactiva el modo de ahorro energético"""
        self.modo_ahorro = False