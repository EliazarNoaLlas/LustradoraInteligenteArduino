import random

from controllers.controlador_actuadores import ControladorActuadores
from core import robot
from core.entorno import Entorno
from core.enums import AlgoritmoNavegacion, EstadoCelda, AccionAgente
from core.estadisticas import EstadisticasSimulacion
from typing import Tuple, List


class AgenteReactivoSimple:
    """
    Agente reactivo simple con diferentes algoritmos de navegación
    y capacidades de análisis de comportamiento.
    """

    def __init__(self, filas: int, columnas: int, algoritmo: AlgoritmoNavegacion = AlgoritmoNavegacion.ALEATORIO):
        self.posicion = (0, 0)
        self.filas = filas
        self.columnas = columnas
        self.algoritmo = algoritmo
        self.direccion_actual = 0  # Para algoritmos direccionales
        self.estadisticas = EstadisticasSimulacion()
        self.historial_posiciones = [self.posicion]

    def percibir(self, entorno: Entorno) -> str:
        """Percibe el estado de la celda actual"""
        return entorno.obtener_estado_celda(self.posicion)

    def decidir(self, percepcion: str) -> AccionAgente:
        """Decide la acción basada en la percepción"""
        if percepcion == EstadoCelda.SUCIA.value:
            return AccionAgente.LIMPIAR
        else:
            return AccionAgente.MOVER

    def obtener_movimientos_validos(self) -> List[Tuple[int, int]]:
        """Obtiene todos los movimientos válidos desde la posición actual"""
        x, y = self.posicion
        movimientos = []

        # Arriba, Abajo, Izquierda, Derecha
        direcciones = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        for dx, dy in direcciones:
            nuevo_x, nuevo_y = x + dx, y + dy
            if 0 <= nuevo_x < self.filas and 0 <= nuevo_y < self.columnas:
                movimientos.append((nuevo_x, nuevo_y))

        return movimientos

    def mover_aleatorio(self):
        """Movimiento aleatorio simple"""
        movimientos_validos = self.obtener_movimientos_validos()
        if movimientos_validos:
            self.posicion = random.choice(movimientos_validos)

    def mover_zigzag(self):
        """Movimiento en patrón zig-zag"""
        x, y = self.posicion

        # Si estamos en una fila par, nos movemos hacia la derecha
        if x % 2 == 0:
            if y < self.columnas - 1:
                self.posicion = (x, y + 1)
            elif x < self.filas - 1:
                self.posicion = (x + 1, y)
        # Si estamos en una fila impar, nos movemos hacia la izquierda
        else:
            if y > 0:
                self.posicion = (x, y - 1)
            elif x < self.filas - 1:
                self.posicion = (x + 1, y)

    def mover_espiral(self):
        """Movimiento en patrón espiral"""
        # Implementación simplificada de espiral
        movimientos_validos = self.obtener_movimientos_validos()
        if movimientos_validos:
            # Prioridad: derecha, abajo, izquierda, arriba
            x, y = self.posicion
            preferencias = [(x, y + 1), (x + 1, y), (x, y - 1), (x - 1, y)]

            for pref in preferencias:
                if pref in movimientos_validos:
                    self.posicion = pref
                    break

    def mover(self):
        """Ejecuta el movimiento según el algoritmo seleccionado"""
        if self.algoritmo == AlgoritmoNavegacion.ALEATORIO:
            self.mover_aleatorio()
        elif self.algoritmo == AlgoritmoNavegacion.ZIGZAG:
            self.mover_zigzag()
        elif self.algoritmo == AlgoritmoNavegacion.ESPIRAL:
            self.mover_espiral()
        else:
            self.mover_aleatorio()  # Por defecto

        self.historial_posiciones.append(self.posicion)
        self.estadisticas.movimientos += 1

    def actuar(self, accion: AccionAgente, entorno: Entorno) -> str:
        """Ejecuta la acción decidida"""
        mensaje = ""

        if accion == AccionAgente.LIMPIAR:
            if entorno.limpiar_celda(self.posicion):
                self.estadisticas.celdas_limpiadas += 1
                mensaje = f"🧹 Limpiando celda en {self.posicion}"
            else:
                mensaje = f"✨ Celda ya limpia en {self.posicion}"
        elif accion == AccionAgente.MOVER:
            posicion_anterior = self.posicion
            self.mover()
            mensaje = f"🤖 Moviéndose de {posicion_anterior} a {self.posicion}"

        entorno.marcar_visitada(self.posicion)
        self.estadisticas.pasos_totales += 1
        self.estadisticas.cobertura_porcentaje = entorno.obtener_cobertura()

        return mensaje
