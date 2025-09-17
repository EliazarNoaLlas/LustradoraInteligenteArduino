import time


class ComunicacionESP32:
    """
    Simula la comunicación con el módulo ESP32 para control remoto
    y transmisión de datos
    """

    def __init__(self):
        self.conectado = False
        self.direccion_ip = "192.168.1.100"  # IP simulada
        self.puerto = 8080
        self.buffer_datos = []

    def conectar(self) -> bool:
        """Simula la conexión WiFi"""
        self.conectado = True
        return True

    def enviar_datos(self, datos: dict) -> bool:
        """Simula el envío de datos"""
        if not self.conectado:
            return False

        self.buffer_datos.append({
            'timestamp': time.time(),
            'datos': datos
        })

        # Mantener solo los últimos 100 registros
        if len(self.buffer_datos) > 100:
            self.buffer_datos.pop(0)

        return True

    def recibir_comandos(self) -> dict:
        """Simula la recepción de comandos remotos"""
        # En una implementación real, esto recibiría comandos vía WiFi
        comandos_simulados = {
            'iniciar': False,
            'pausar': False,
            'detener': False,
            'cambiar_algoritmo': None,
            'ajustar_velocidad': None
        }

        return comandos_simulados