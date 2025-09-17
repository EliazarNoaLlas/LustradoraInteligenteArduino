from PySide6.QtWidgets import QFrame
from core.enums import EstadoCelda


class CeldaWidget(QFrame):
    """Widget personalizado para representar cada celda del entorno"""

    def __init__(self):
        super().__init__()
        self.estado = EstadoCelda.LIMPIA
        self.tiene_agente = False
        self.visitada = False
        self.setFixedSize(60, 60)
        self.setStyleSheet(self.obtener_estilo())

    def actualizar_estado(self, estado: EstadoCelda, tiene_agente: bool = False, visitada: bool = False):
        """Actualiza el estado visual de la celda"""
        self.estado = estado
        self.tiene_agente = tiene_agente
        self.visitada = visitada
        self.setStyleSheet(self.obtener_estilo())

    def obtener_estilo(self) -> str:
        """Genera el estilo CSS para la celda"""
        if self.tiene_agente:
            return """
                QFrame {
                    background-color: #4CAF50;
                    border: 3px solid #2196F3;
                    border-radius: 8px;
                    font-size: 24px;
                }
            """
        elif self.estado == EstadoCelda.SUCIA:
            return """
                QFrame {
                    background-color: #8D4004;
                    border: 2px solid #5D2D02;
                    border-radius: 8px;
                    font-size: 24px;
                }
            """
        elif self.visitada:
            return """
                QFrame {
                    background-color: #E3F2FD;
                    border: 2px solid #BBDEFB;
                    border-radius: 8px;
                    font-size: 24px;
                }
            """
        else:
            return """
                QFrame {
                    background-color: #F5F5F5;
                    border: 2px solid #E0E0E0;
                    border-radius: 8px;
                    font-size: 24px;
                }
            """
