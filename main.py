import sys

from PySide6.QtWidgets import QApplication

from ui.main_window import LustradoraInteligenteGUI


def main():
    """Función principal de la aplicación"""
    try:
        # Crear aplicación Qt
        app = QApplication(sys.argv)
        app.setApplicationName("Lustradora Inteligente")
        app.setApplicationVersion("2.0")
        app.setOrganizationName("Robótica Avanzada")

        # Crear y mostrar ventana principal
        ventana = LustradoraInteligenteGUI()
        ventana.show()

        # Ejecutar aplicación
        sys.exit(app.exec())

    except Exception as e:
        print(f"Error al ejecutar la aplicación: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
