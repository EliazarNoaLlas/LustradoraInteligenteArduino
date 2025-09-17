# 🤖 Lustradora Inteligente - Agente Reactivo Simple

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://python.org)
[![PySide6](https://img.shields.io/badge/GUI-PySide6-green.svg)](https://pyside.org)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Status](https://img.shields.io/badge/status-active-success.svg)]()

> **Un sistema de simulación avanzada para el estudio de agentes reactivos simples en robótica autónoma**

La Lustradora Inteligente es una aplicación educativa que simula un robot autónomo de limpieza operando sobre un entorno discretizado (matriz 4×4). El sistema implementa un **agente reactivo simple** que percibe, decide y actúa basándose únicamente en la información de su celda actual, sin planificación de rutas.

## 📊 Imágenes  del Proyecto
![img.png](img.png)
![img_1.png](img_1.png)
![img_2.png](img_2.png)
![img_3.png](img_3.png)
![img_4.png](img_4.png)
![img_5.png](img_5.png)

## 🎯 Características Principales

### 🧠 Agente Reactivo Simple
- **Percepción local**: Solo analiza la celda actual
- **Lógica reactiva**: Si está sucia → limpia, si está limpia → se mueve
- **Sin planificación**: Comportamiento puramente reactivo
- **Múltiples algoritmos**: Random Walk, Zig-Zag, Espiral, Wall Following

### 🎮 Interfaz Gráfica Moderna
- **Visualización en tiempo real** del entorno 4×4
- **Controles intuitivos** para simulación (iniciar/pausar/detener)
- **Estadísticas detalladas** y métricas de rendimiento
- **Tema oscuro profesional** con animaciones fluidas
- **Log de acciones** con timestamps

### 🔧 Simulación de Hardware
- **Sensor TCS34725**: Detección de color RGB para identificar suciedad
- **Motor NEMA17**: Sistema de desplazamiento paso a paso
- **Servomotor MG996R**: Mecanismo de limpieza rotativo
- **Módulo ESP32**: Comunicación WiFi y control remoto
- **Batería LiPo 7.4V**: Gestión energética inteligente

### 📊 Análisis y Métricas
- **Cobertura del entorno**: Porcentaje de área explorada
- **Eficiencia de limpieza**: Celdas limpiadas por movimiento
- **Tiempo de ejecución**: Duración total de la simulación
- **Patrones de movimiento**: Historial de posiciones visitadas
- **Consumo energético**: Optimización de recursos

## 🚀 Instalación Rápida

### Prerrequisitos
- Python 3.8 o superior
- Sistema operativo: Windows 10+, macOS 10.14+, Ubuntu 18.04+

### Instalación desde PyPI
```bash
pip install lustradora-inteligente
```

### Instalación desde código fuente
```bash
# Clonar el repositorio
git clone https://github.com/tu-usuario/lustradora-inteligente.git
cd lustradora-inteligente

# Crear entorno virtual
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Ejecutar aplicación
python src/main.py
```

## 🎮 Uso Básico

### Inicio Rápido
```python
from lustradora_inteligente import LustradoraInteligenteGUI
import sys
from PySide6.QtWidgets import QApplication

app = QApplication(sys.argv)
ventana = LustradoraInteligenteGUI()
ventana.show()
app.exec()
```

### Configuración del Entorno
1. **Tamaño de matriz**: Ajusta entre 3×3 y 8×8 celdas
2. **Algoritmo de navegación**: Selecciona entre 4 estrategias diferentes
3. **Velocidad de simulación**: Controla la velocidad de ejecución (1-10 pasos/seg)
4. **Nivel de suciedad**: Configura la probabilidad inicial de celdas sucias

### Controles de Simulación
- **▶️ Iniciar**: Comienza la simulación con los parámetros configurados
- **⏸️ Pausar/Reanudar**: Pausa o reanuda la ejecución en tiempo real
- **⏹️ Detener**: Termina la simulación actual
- **🔄 Nueva Simulación**: Reinicia con una configuración de suciedad aleatoria

## 📚 Algoritmos de Navegación

### 1. Random Walk (Camino Aleatorio)
```python
def mover_aleatorio(self):
    movimientos_validos = self.obtener_movimientos_validos()
    if movimientos_validos:
        self.posicion = random.choice(movimientos_validos)
```
- **Ventajas**: Simple, cubre todo el espacio eventualmente
- **Desventajas**: Ineficiente, muchos movimientos redundantes

### 2. Zig-Zag Sweep
```python
def mover_zigzag(self):
    x, y = self.posicion
    if x % 2 == 0:  # Fila par: avanza a la derecha
        if y < self.columnas - 1:
            self.posicion = (x, y + 1)
        elif x < self.filas - 1:
            self.posicion = (x + 1, y)
```
- **Ventajas**: Cobertura sistemática, muy eficiente
- **Desventajas**: Predecible, no se adapta a obstáculos

### 3. Espiral
- **Ventajas**: Cobertura completa desde el centro
- **Desventajas**: Complejidad media, requiere más lógica

### 4. Wall Following
- **Ventajas**: Garantiza cobertura en espacios cerrados
- **Desventajas**: Puede ser lento en espacios abiertos

## 🏗️ Arquitectura del Sistema

### Estructura de Capas
```
┌─────────────────────────────┐
│     Capa de Presentación    │  ← PySide6 GUI
├─────────────────────────────┤
│   Capa de Lógica de Negocio │  ← Agente Reactivo, FSM
├─────────────────────────────┤
│  Capa de Hardware Simulado  │  ← Sensores, Actuadores
├─────────────────────────────┤
│     Capa de Servicios       │  ← Comunicación, Energía
├─────────────────────────────┤
│      Capa de Datos          │  ← Entorno, Navegación
└─────────────────────────────┘
```

### Patrones de Diseño Implementados

#### State Machine (Máquina de Estados)
```python
class EstadoAgente(Enum):
    INACTIVO = "idle"
    PERCIBIENDO = "perceiving"
    DECIDIENDO = "deciding"
    ACTUANDO = "acting"
    REPORTANDO = "reporting"
```

#### Strategy Pattern (Algoritmos de Navegación)
```python
class EstrategiaNavegacion(ABC):
    @abstractmethod
    def calcular_siguiente_movimiento(self, agente, entorno):
        pass
```

#### Observer Pattern (Actualizaciones de Estado)
```python
class ObservadorSimulacion(ABC):
    @abstractmethod
    def on_estado_cambiado(self, evento):
        pass
```

## 🔬 Componentes Técnicos

### Sensores Simulados
- **TCS34725 RGB**: Detección de color con valores R, G, B y nivel de confianza
- **Sensor de Movimiento**: Velocidad, aceleración y dirección
- **Sensor de Batería**: Nivel, voltaje, tiempo restante y estado crítico

### Actuadores Simulados
- **Motor de Limpieza**: Servomotor MG996R con control de intensidad
- **Motor de Desplazamiento**: NEMA17 con control de pasos y velocidad
- **Sistema de Navegación**: Mapeo interno y planificación básica de rutas

### Gestión Energética
- **Monitoreo de batería**: LiPo 7.4V con 2500mAh simulados
- **Optimización de consumo**: Perfil energético por tipo de acción
- **Modo de ahorro**: Reducción automática del consumo al 70%

## 📈 Métricas y Análisis

### Estadísticas en Tiempo Real
- **Pasos totales**: Número total de ciclos de percepción-acción
- **Celdas limpiadas**: Cantidad de celdas que estaban sucias y fueron limpiadas
- **Movimientos**: Número de desplazamientos entre celdas
- **Cobertura**: Porcentaje del entorno explorado
- **Tiempo transcurrido**: Duración total de la simulación

### Indicadores de Rendimiento
```python
eficiencia_limpieza = celdas_limpiadas / pasos_totales
ratio_exploracion = movimientos / pasos_totales
tiempo_promedio_por_celda = tiempo_total / celdas_visitadas
```

## 🧪 Testing y Validación

### Ejecución de Tests
```bash
# Ejecutar todos los tests
python -m pytest tests/

# Test específico del agente reactivo
python -m pytest tests/test_agente.py -v

# Test de integración con cobertura
python -m pytest tests/test_integracion.py --cov=src
```

### Casos de Prueba Principales
- **Test del Agente**: Validación de ciclo percepción-decisión-acción
- **Test del Entorno**: Verificación de estados de celdas y transiciones
- **Test de Sensores**: Simulación de lecturas RGB y detección de suciedad
- **Test de Algoritmos**: Validación de patrones de navegación
- **Test de Integración**: Pruebas de extremo a extremo del sistema completo

## 📖 Documentación Adicional

- **[Manual de Usuario](docs/manual_usuario.md)**: Guía detallada de uso
- **[Arquitectura del Sistema](docs/arquitectura.md)**: Diseño técnico y patrones
- **[Referencia de API](docs/api_reference.md)**: Documentación de clases y métodos
- **[Guía de Contribución](CONTRIBUTING.md)**: Cómo contribuir al proyecto

## 🎓 Aplicaciones Educativas

### Conceptos de Robótica
- **Agentes reactivos**: Diferencia entre reactivo y deliberativo
- **Percepción-acción**: Ciclo básico de la robótica autónoma
- **Navegación**: Algoritmos de exploración y cobertura
- **Simulación**: Modelado de hardware sin componentes físicos

### Inteligencia Artificial
- **Máquinas de estado**: Modelado de comportamiento mediante FSM
- **Algoritmos de búsqueda**: Exploración no informada del espacio
- **Toma de decisiones**: Reglas reactivas simples vs. planificación
- **Análisis de rendimiento**: Métricas y evaluación de algoritmos

### Sistemas Embebidos
- **Sensores**: Integración y procesamiento de datos sensoriales
- **Actuadores**: Control de motores y mecanismos
- **Comunicación**: Protocolos inalámbricos y transmisión de datos
- **Gestión energética**: Optimización de recursos limitados

## 🤝 Contribuir

Las contribuciones son bienvenidas. Para cambios importantes, abre un issue primero para discutir los cambios propuestos.

### Proceso de Contribución
1. Fork el repositorio
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

### Estándares de Código
- **PEP 8**: Estilo de código Python
- **Type Hints**: Anotaciones de tipo para mejor documentación
- **Docstrings**: Documentación de funciones y clases
- **Tests**: Cobertura mínima del 80%

## 📄 Licencia

Este proyecto está licenciado bajo la Licencia MIT - ver el archivo [LICENSE](LICENSE) para más detalles.

## 👨‍💻 Autores

- **Sistema de IA** - *Desarrollo inicial* - [GitHub](https://github.com/autor)

## 🙏 Agradecimientos

- Inspirado en los principios de la robótica educativa
- Basado en algoritmos clásicos de robots de limpieza (Roomba)
- Interfaz gráfica moderna con PySide6
- Simulación de hardware para aprendizaje sin componentes físicos

## 📊 Estado del Proyecto

- ✅ **Versión 2.0** - Interfaz gráfica completa con PySide6
- ✅ **Simulación de hardware** - Sensores y actuadores completamente funcionales
- ✅ **Múltiples algoritmos** - 4 estrategias de navegación implementadas
- ✅ **Documentación completa** - Manual de usuario y referencias técnicas
- 🔄 **En desarrollo** - Integración con hardware real (Arduino/ESP32)
- 📋 **Planeado** - Aprendizaje por refuerzo y optimización automática


---

**¿Encontraste un bug?** [Reporta aquí](https://github.com/tu-usuario/lustradora-inteligente/issues)
**¿Tienes una sugerencia?** [Abre un issue](https://github.com/tu-usuario/lustradora-inteligente/issues/new)
**¿Necesitas ayuda?** [Consulta la documentación](docs/manual_usuario.md)