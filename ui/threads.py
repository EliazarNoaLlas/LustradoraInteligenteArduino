from PySide6.QtCore import QThread, Signal
import time

from core.agente import AgenteReactivoSimple
from core.entorno import Entorno


class SimulacionThread(QThread):
    """Hilo separado para ejecutar la simulación sin bloquear la UI"""

    actualizar_interfaz = Signal(object, object, str)  # entorno, agente, mensaje
    simulacion_terminada = Signal(object)  # estadisticas

    def __init__(self, entorno: Entorno, agente: AgenteReactivoSimple, velocidad: float = 1.0):
        super().__init__()
        self.entorno = entorno
        self.agente = agente
        self.velocidad = velocidad
        self.ejecutando = False
        self.pausado = False

    def run(self):
        """Ejecuta la simulación en el hilo separado"""
        self.ejecutando = True
        inicio_tiempo = time.time()

        while self.ejecutando and not self.entorno.todo_limpio():
            if not self.pausado:
                # Ciclo reactivo del agente
                percepcion = self.agente.percibir(self.entorno)
                accion = self.agente.decidir(percepcion)
                mensaje = self.agente.actuar(accion, self.entorno)

                # Emitir señal para actualizar la interfaz
                self.actualizar_interfaz.emit(self.entorno, self.agente, mensaje)

                # Pausa según la velocidad configurada
                time.sleep(1.0 / self.velocidad)

        # Calcular estadísticas finales
        self.agente.estadisticas.tiempo_transcurrido = time.time() - inicio_tiempo
        self.simulacion_terminada.emit(self.agente.estadisticas)

    def pausar(self):
        """Pausa la simulación"""
        self.pausado = True

    def reanudar(self):
        """Reanuda la simulación"""
        self.pausado = False

    def detener(self):
        """Detiene la simulación"""
        self.ejecutando = False
        self.wait()
