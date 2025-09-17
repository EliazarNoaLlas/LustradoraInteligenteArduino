from typing import Tuple

from controllers.motor_desplazamiento import MotorDesplazamiento
from controllers.motor_limpieza import MotorLimpieza
from controllers.sistema_navegacion import SistemaNavegacion


class ControladorActuadores:
    """
    Controla los actuadores del robot (motores, mecanismo de limpieza)
    """

    def __init__(self):
        self.motor_limpieza = MotorLimpieza()
        self.motor_desplazamiento = MotorDesplazamiento()
        self.sistema_navegacion = SistemaNavegacion()

    def ejecutar_limpieza(self, intensidad: float = 1.0) -> bool:
        """Ejecuta el proceso de limpieza"""
        return self.motor_limpieza.activar(intensidad)

    def mover_a_posicion(self, destino: Tuple[int, int]) -> bool:
        """Mueve el robot a una posición específica"""
        return self.motor_desplazamiento.mover_a(destino)