# core/robot.py
from controllers.controlador_actuadores import ControladorActuadores
from controllers.gestor_energia import GestorEnergia

class Robot:
    def __init__(self):
        self.actuadores = ControladorActuadores()
        self.energia = GestorEnergia()

    def mover_a(self, destino):
        """Mueve el robot a una celda destino usando motores"""
        self.energia.optimizar_consumo("movimiento")
        return self.actuadores.mover_a_posicion(destino)

    def limpiar(self, intensidad=1.0):
        """Activa el motor de limpieza"""
        self.energia.optimizar_consumo("limpieza")
        return self.actuadores.ejecutar_limpieza(intensidad)

    def estado(self):
        """Devuelve estado general del robot"""
        return {
            "bateria": self.energia.sensor_bateria.obtener_nivel(),
            "motor_desplazamiento": self.actuadores.motor_desplazamiento.obtener_estado(),
            "motor_limpieza": self.actuadores.motor_limpieza.obtener_estado(),
            "mapa": self.actuadores.sistema_navegacion.mapa_interno
        }
