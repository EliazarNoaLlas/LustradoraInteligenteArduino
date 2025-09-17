import time

from PySide6.QtGui import QFont, QTextCursor
from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QPushButton, QTextEdit, QProgressBar, QLabel, QComboBox, QSpinBox, QGroupBox
)
from PySide6.QtCore import Qt
from core.entorno import Entorno
from core.agente import AgenteReactivoSimple
from core.enums import AlgoritmoNavegacion, EstadoCelda
from core.robot import Robot
from ui.celda_widget import CeldaWidget
from ui.threads import SimulacionThread
from sensors.manejador_sensores import ManejadorSensores


class LustradoraInteligenteGUI(QMainWindow):
    """Interfaz gráfica principal de la aplicación"""

    def __init__(self):
        super().__init__()
        self.entorno = None
        self.agente = None
        self.simulacion_thread = None
        self.celdas_widgets = []

        self.configurar_ventana()
        self.crear_interfaz()
        self.aplicar_tema_oscuro()
        self.inicializar_simulacion()

    def configurar_ventana(self):
        """Configura las propiedades básicas de la ventana"""
        self.setWindowTitle("🤖 Lustradora Inteligente - Agente Reactivo Simple")
        self.setMinimumSize(1200, 800)
        self.resize(1400, 900)

    def crear_interfaz(self):
        """Crea todos los widgets de la interfaz"""
        widget_central = QWidget()
        self.setCentralWidget(widget_central)

        layout_principal = QHBoxLayout(widget_central)

        # Panel izquierdo: Configuración y controles
        self.crear_panel_control(layout_principal)

        # Panel central: Visualización del entorno
        self.crear_panel_simulacion(layout_principal)

        # Panel derecho: Estadísticas y log
        self.crear_panel_estadisticas(layout_principal)

    def crear_panel_control(self, layout_padre):
        """Crea el panel de controles"""
        grupo_control = QGroupBox("🎛️ Controles de Simulación")
        grupo_control.setMaximumWidth(300)
        layout_padre.addWidget(grupo_control)

        layout_control = QVBoxLayout(grupo_control)

        # Configuración del entorno
        grupo_entorno = QGroupBox("🌍 Configuración del Entorno")
        layout_entorno = QVBoxLayout(grupo_entorno)

        layout_control.addWidget(grupo_entorno)

        # Tamaño de la matriz
        layout_entorno.addWidget(QLabel("Tamaño de la matriz:"))
        self.spin_filas = QSpinBox()
        self.spin_filas.setRange(3, 8)
        self.spin_filas.setValue(4)
        layout_entorno.addWidget(QLabel("Filas:"))
        layout_entorno.addWidget(self.spin_filas)

        self.spin_columnas = QSpinBox()
        self.spin_columnas.setRange(3, 8)
        self.spin_columnas.setValue(4)
        layout_entorno.addWidget(QLabel("Columnas:"))
        layout_entorno.addWidget(self.spin_columnas)

        # Algoritmo de navegación
        layout_entorno.addWidget(QLabel("Algoritmo de navegación:"))
        self.combo_algoritmo = QComboBox()
        for algoritmo in AlgoritmoNavegacion:
            self.combo_algoritmo.addItem(algoritmo.value, algoritmo)
        layout_entorno.addWidget(self.combo_algoritmo)

        # Velocidad de simulación
        layout_entorno.addWidget(QLabel("Velocidad (pasos/seg):"))
        self.spin_velocidad = QSpinBox()
        self.spin_velocidad.setRange(1, 10)
        self.spin_velocidad.setValue(2)
        layout_entorno.addWidget(self.spin_velocidad)

        # Botones de control
        grupo_botones = QGroupBox("🎮 Control de Simulación")
        layout_botones = QVBoxLayout(grupo_botones)
        layout_control.addWidget(grupo_botones)

        self.btn_nueva_simulacion = QPushButton("🔄 Nueva Simulación")
        self.btn_nueva_simulacion.clicked.connect(self.nueva_simulacion)
        layout_botones.addWidget(self.btn_nueva_simulacion)

        self.btn_iniciar = QPushButton("▶️ Iniciar")
        self.btn_iniciar.clicked.connect(self.iniciar_simulacion)
        layout_botones.addWidget(self.btn_iniciar)

        self.btn_pausar = QPushButton("⏸️ Pausar")
        self.btn_pausar.clicked.connect(self.pausar_simulacion)
        self.btn_pausar.setEnabled(False)
        layout_botones.addWidget(self.btn_pausar)

        self.btn_detener = QPushButton("⏹️ Detener")
        self.btn_detener.clicked.connect(self.detener_simulacion)
        self.btn_detener.setEnabled(False)
        layout_botones.addWidget(self.btn_detener)

        layout_control.addStretch()

    def crear_panel_simulacion(self, layout_padre):
        """Crea el panel de visualización del entorno"""
        grupo_simulacion = QGroupBox("🎯 Simulación del Entorno")
        layout_padre.addWidget(grupo_simulacion)

        layout_sim = QVBoxLayout(grupo_simulacion)

        # Información del estado actual
        self.label_estado = QLabel("Estado: Listo para iniciar")
        self.label_estado.setFont(QFont("Arial", 12, QFont.Bold))
        layout_sim.addWidget(self.label_estado)

        # Barra de progreso
        self.progress_limpieza = QProgressBar()
        self.progress_limpieza.setFormat("Progreso de limpieza: %p%")
        layout_sim.addWidget(self.progress_limpieza)

        # Grid del entorno
        self.widget_grid = QWidget()
        self.layout_grid = QGridLayout(self.widget_grid)
        self.layout_grid.setSpacing(2)
        layout_sim.addWidget(self.widget_grid, alignment=Qt.AlignCenter)

        layout_sim.addStretch()

    def crear_panel_estadisticas(self, layout_padre):
        """Crea el panel de estadísticas y log"""
        grupo_stats = QGroupBox("📊 Estadísticas y Log")
        grupo_stats.setMaximumWidth(350)
        layout_padre.addWidget(grupo_stats)

        layout_stats = QVBoxLayout(grupo_stats)

        # Estadísticas en tiempo real
        self.label_pasos = QLabel("Pasos totales: 0")
        self.label_limpiadas = QLabel("Celdas limpiadas: 0")
        self.label_movimientos = QLabel("Movimientos: 0")
        self.label_cobertura = QLabel("Cobertura: 0%")
        self.label_tiempo = QLabel("Tiempo: 0.0s")

        for label in [self.label_pasos, self.label_limpiadas, self.label_movimientos,
                      self.label_cobertura, self.label_tiempo]:
            label.setFont(QFont("Arial", 10))
            layout_stats.addWidget(label)

        # Log de acciones
        layout_stats.addWidget(QLabel("📝 Log de Acciones:"))
        self.text_log = QTextEdit()
        self.text_log.setMaximumHeight(300)
        self.text_log.setReadOnly(True)
        layout_stats.addWidget(self.text_log)

        layout_stats.addStretch()

    def aplicar_tema_oscuro(self):
        """Aplica un tema oscuro moderno a la aplicación"""
        self.setStyleSheet("""
            QMainWindow {
                background-color: #2b2b2b;
                color: #ffffff;
            }
            QGroupBox {
                font-weight: bold;
                border: 2px solid #555555;
                border-radius: 8px;
                margin-top: 1ex;
                padding-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 10px 0 10px;
            }
            QPushButton {
                background-color: #0d7377;
                color: white;
                border: none;
                border-radius: 6px;
                padding: 8px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #14a085;
            }
            QPushButton:pressed {
                background-color: #0a5d61;
            }
            QPushButton:disabled {
                background-color: #555555;
                color: #999999;
            }
            QTextEdit {
                background-color: #1e1e1e;
                color: #ffffff;
                border: 1px solid #555555;
                border-radius: 4px;
                padding: 5px;
            }
            QProgressBar {
                border: 2px solid #555555;
                border-radius: 8px;
                text-align: center;
                font-weight: bold;
            }
            QProgressBar::chunk {
                background-color: #4CAF50;
                border-radius: 6px;
            }
        """)

    def crear_grid_entorno(self):
        """Crea el grid visual del entorno"""
        # Limpiar grid anterior
        for i in reversed(range(self.layout_grid.count())):
            self.layout_grid.itemAt(i).widget().setParent(None)

        self.celdas_widgets = []

        for i in range(self.entorno.filas):
            fila_widgets = []
            for j in range(self.entorno.columnas):
                celda = CeldaWidget()
                self.layout_grid.addWidget(celda, i, j)
                fila_widgets.append(celda)
            self.celdas_widgets.append(fila_widgets)

        self.actualizar_visualizacion()

    def actualizar_visualizacion(self):
        """Actualiza la visualización del entorno"""
        if not self.entorno or not self.agente:
            return

        for i in range(self.entorno.filas):
            for j in range(self.entorno.columnas):
                estado = EstadoCelda.SUCIA if self.entorno.matriz[i, j] == "💩" else EstadoCelda.LIMPIA
                tiene_agente = (i, j) == self.agente.posicion
                visitada = self.entorno.matriz_visitada[i, j]

                self.celdas_widgets[i][j].actualizar_estado(estado, tiene_agente, visitada)

    def inicializar_simulacion(self):
        """Inicializa una nueva simulación con los parámetros actuales"""
        filas = self.spin_filas.value()
        columnas = self.spin_columnas.value()
        algoritmo = self.combo_algoritmo.currentData()

        self.entorno = Entorno(filas, columnas, probabilidad_suciedad=0.4)
        self.agente = AgenteReactivoSimple(filas, columnas, algoritmo)

        self.crear_grid_entorno()
        self.actualizar_estadisticas()

        # Actualizar barra de progreso
        total_celdas = filas * columnas
        celdas_sucias = self.entorno.obtener_celdas_sucias()
        progreso = ((total_celdas - celdas_sucias) / total_celdas) * 100
        self.progress_limpieza.setValue(int(progreso))

        self.label_estado.setText("Estado: Simulación lista")
        self.text_log.clear()
        self.agregar_log("🎯 Nueva simulación inicializada")

    def nueva_simulacion(self):
        """Crea una nueva simulación"""
        if self.simulacion_thread and self.simulacion_thread.isRunning():
            self.detener_simulacion()

        self.inicializar_simulacion()

    def iniciar_simulacion(self):
        """Inicia la simulación"""
        if not self.entorno or not self.agente:
            return

        velocidad = self.spin_velocidad.value()

        self.simulacion_thread = SimulacionThread(self.entorno, self.agente, velocidad)
        self.simulacion_thread.actualizar_interfaz.connect(self.on_actualizar_interfaz)
        self.simulacion_thread.simulacion_terminada.connect(self.on_simulacion_terminada)

        self.simulacion_thread.start()

        self.btn_iniciar.setEnabled(False)
        self.btn_pausar.setEnabled(True)
        self.btn_detener.setEnabled(True)

        self.label_estado.setText("Estado: Simulación en ejecución")
        self.agregar_log("▶️ Simulación iniciada")

    def pausar_simulacion(self):
        """Pausa o reanuda la simulación"""
        if not self.simulacion_thread:
            return

        if self.simulacion_thread.pausado:
            self.simulacion_thread.reanudar()
            self.btn_pausar.setText("⏸️ Pausar")
            self.label_estado.setText("Estado: Simulación en ejecución")
            self.agregar_log("▶️ Simulación reanudada")
        else:
            self.simulacion_thread.pausar()
            self.btn_pausar.setText("▶️ Reanudar")
            self.label_estado.setText("Estado: Simulación pausada")
            self.agregar_log("⏸️ Simulación pausada")

    def detener_simulacion(self):
        """Detiene la simulación"""
        if self.simulacion_thread:
            self.simulacion_thread.detener()
            self.simulacion_thread = None

        self.btn_iniciar.setEnabled(True)
        self.btn_pausar.setEnabled(False)
        self.btn_pausar.setText("⏸️ Pausar")
        self.btn_detener.setEnabled(False)

        self.label_estado.setText("Estado: Simulación detenida")
        self.agregar_log("⏹️ Simulación detenida")

    def on_actualizar_interfaz(self, entorno, agente, mensaje):
        """Callback para actualizar la interfaz desde el hilo de simulación"""
        self.actualizar_visualizacion()
        self.actualizar_estadisticas()
        self.agregar_log(mensaje)

        # Actualizar barra de progreso
        total_celdas = self.entorno.filas * self.entorno.columnas
        celdas_sucias = self.entorno.obtener_celdas_sucias()
        progreso = ((total_celdas - celdas_sucias) / total_celdas) * 100
        self.progress_limpieza.setValue(int(progreso))

    def on_simulacion_terminada(self, estadisticas):
        """Callback para cuando la simulación termina"""
        self.detener_simulacion()
        self.label_estado.setText("Estado: ✅ Simulación completada")

        mensaje_final = (
            f"🎉 ¡Simulación completada!\n"
            f"📊 Estadísticas finales:\n"
            f"   • Pasos totales: {estadisticas.pasos_totales}\n"
            f"   • Celdas limpiadas: {estadisticas.celdas_limpiadas}\n"
            f"   • Movimientos: {estadisticas.movimientos}\n"
            f"   • Cobertura: {estadisticas.cobertura_porcentaje:.1f}%\n"
            f"   • Tiempo: {estadisticas.tiempo_transcurrido:.2f}s"
        )

        self.agregar_log(mensaje_final)

    def actualizar_estadisticas(self):
        """Actualiza las etiquetas de estadísticas"""
        if not self.agente:
            return

        stats = self.agente.estadisticas
        self.label_pasos.setText(f"Pasos totales: {stats.pasos_totales}")
        self.label_limpiadas.setText(f"Celdas limpiadas: {stats.celdas_limpiadas}")
        self.label_movimientos.setText(f"Movimientos: {stats.movimientos}")
        self.label_cobertura.setText(f"Cobertura: {stats.cobertura_porcentaje:.1f}%")

        if hasattr(stats, 'tiempo_transcurrido'):
            self.label_tiempo.setText(f"Tiempo: {stats.tiempo_transcurrido:.2f}s")

    def agregar_log(self, mensaje: str):
        """Agrega un mensaje al log de acciones"""
        timestamp = time.strftime("%H:%M:%S")
        self.text_log.append(f"[{timestamp}] {mensaje}")

        # Mantener solo las últimas 50 líneas
        if self.text_log.document().blockCount() > 50:
            cursor = self.text_log.textCursor()
            cursor.movePosition(cursor.Start)
            cursor.select(cursor.BlockUnderCursor)
            cursor.removeSelectedText()

    def closeEvent(self, event):
        """Maneja el cierre de la aplicación"""
        if self.simulacion_thread and self.simulacion_thread.isRunning():
            self.detener_simulacion()
        event.accept()
