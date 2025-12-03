# 🍓 MADUREX - Sistema de Detección y Clasificación de Fresas

Sistema automatizado de detección y clasificación de fresas mediante visión por computadora, utilizando YOLOv8 y arquitectura distribuida con múltiples dispositivos IoT.

## 📋 Descripción del Proyecto

MADUREX es un sistema robótico integral que combina hardware y software para la detección, clasificación y gestión automatizada de fresas. El sistema utiliza un carrito móvil con sensores IR para navegación, captura de imágenes mediante Raspberry Pi 5, clasificación con IA, y comunicación entre dispositivos para control del flujo de trabajo.

### Características Principales

- ✅ Detección automática de fresas mediante YOLOv8
- ✅ Clasificación por estado de madurez
- ✅ Navegación autónoma con sensor IR
- ✅ Lectura de códigos QR para identificación
- ✅ Almacenamiento en la nube (Supabase)
- ✅ Comunicación serial entre dispositivos
- ✅ Despliegue con Docker

## 🏗️ Arquitectura del Sistema

El proyecto está dividido en tres componentes principales:

```
┌─────────────────────┐
│   Arduino UNO       │
│  (Control Motor)    │
└──────────┬──────────┘
           │ Serial (UART)
           │ Level Shifter
┌──────────▼──────────┐
│  Raspberry Pi Pico W│
│  (Comunicación)     │
└──────────┬──────────┘
           │ Serial (UART)
┌──────────▼──────────┐
│  Raspberry Pi 5     │
│  (IA + Procesamiento)│
│  - Captura imágenes │
│  - Detección YOLOv8 │
│  - Lector QR        │
│  - Supabase         │
└─────────────────────┘
```

## 📁 Estructura del Repositorio

```
MADUREX/
│
├── CODIGO ARDUINO UNO/
│   └── codeArduino.ino          # Control de motores L298N y sensor IR
│
├── CODIGO RASPBERRY PI PICO W/
│   └── codeRaspberryPicoW.py    # Puente de comunicación UART
│
└── CODIGO RASPBERRY PI 5/
    ├── app/
    │   ├── capture.py           # Captura de imágenes con OpenCV
    │   ├── listener_serial.py   # Listener principal del sistema
    │   ├── modelo_fresas.py     # Inferencia con YOLOv8
    │   ├── qr_reader.py         # Detección de códigos QR
    │   ├── settings.py          # Configuración general
    │   └── supabase_client.py   # Cliente para almacenamiento en nube
    ├── imgs/                    # Directorio de imágenes capturadas
    ├── best_fresas.pt           # Modelo YOLOv8 entrenado
    ├── requirements.txt         # Dependencias Python
    └── Dockerfile              # Configuración Docker
```

## 🔧 Componentes de Hardware

### Arduino UNO
- **Función:** Control de motores y detección de línea
- **Componentes:**
  - Driver L298N (control de motores DC)
  - Sensor IR (detección de línea negra/blanca)
  - Level Shifter (3.3V ↔ 5V)
- **Pines:**
  - ENA → D5, ENB → D6 (PWM motores)
  - IN1-IN4 → D8-D11 (dirección motores)
  - IR D0 → D7
  - TX → D3, RX → D2 (UART)

### Raspberry Pi Pico W
- **Función:** Intermediario de comunicación UART
- **Pines:**
  - GP0 (TX), GP1 (RX) - Comunicación con Arduino
  - UART hacia Raspberry Pi 5

### Raspberry Pi 5
- **Función:** Procesamiento de IA y gestión del sistema
- **Componentes:**
  - Cámara USB (captura de imágenes)
  - Puerto Serial USB (comunicación con Pico W)
- **Servicios:**
  - YOLOv8 (Ultralytics)
  - OpenCV
  - Supabase Client

## 🚀 Instalación y Configuración

### Prerrequisitos

- Python 3.11+
- Docker (opcional, para despliegue)
- Arduino IDE
- Thonny o MicroPython para Raspberry Pi Pico W

### 1️⃣ Arduino UNO

```bash
# Abrir Arduino IDE
# Cargar el archivo: CODIGO ARDUINO UNO/codeArduino.ino
# Seleccionar placa: Arduino UNO
# Seleccionar puerto COM correspondiente
# Compilar y subir
```

**Configuración:**
- Conectar L298N según diagrama de pines
- Conectar sensor IR a D7
- Conectar Level Shifter entre Arduino (5V) y Pico W (3.3V)

### 2️⃣ Raspberry Pi Pico W

```bash
# Instalar MicroPython en Pico W
# Abrir Thonny IDE
# Copiar el código de: CODIGO RASPBERRY PI PICO W/codeRaspberryPicoW.py
# Guardar como main.py en el Pico W
```

**Configuración:**
- Conectar GP0 (TX) y GP1 (RX) al Level Shifter
- Conectar alimentación USB o externa

### 3️⃣ Raspberry Pi 5

#### Opción A: Instalación Manual

```bash
cd "CODIGO RASPBERRY PI 5"
pip install -r requirements.txt
```

#### Opción B: Docker (Recomendado)

```bash
cd "CODIGO RASPBERRY PI 5"
docker build -t madurex-app .
docker run --device=/dev/video0 --device=/dev/ttyUSB0 -v $(pwd)/imgs:/app/imgs madurex-app
```

**Configuración de Variables de Entorno:**

Crear archivo `.env` en `CODIGO RASPBERRY PI 5/app/`:

```env
SUPABASE_URL=https://tu-proyecto.supabase.co
SUPABASE_KEY=tu-clave-api
SUPABASE_BUCKET=fresas
SERIAL_PORT=/dev/ttyUSB0
BAUD_RATE=9600
N_FOTOS=3
INTERVALO=1
```

## 🎮 Uso del Sistema

### Flujo de Trabajo

1. **Inicio del Sistema:**
   ```bash
   # En Raspberry Pi 5
   python app/listener_serial.py
   ```

2. **Operación:**
   - El carrito se mueve siguiendo la línea blanca
   - Al detectar línea negra, se detiene
   - Arduino envía señal "1" → Pico W → Raspberry Pi 5
   - Raspberry Pi 5 captura imágenes
   - Detecta QR para identificación
   - Ejecuta modelo YOLOv8 para clasificación
   - Sube resultados a Supabase
   - Envía confirmación para reanudar movimiento

3. **Monitoreo:**
   - Revisar logs en terminal
   - Verificar imágenes en carpeta `imgs/`
   - Consultar base de datos en Supabase

## 🤖 Modelo de IA

### YOLOv8 - Detección de Fresas

- **Framework:** Ultralytics YOLOv8
- **Clases:** Fresas en diferentes estados de madurez
- **Archivo:** `best_fresas.pt`
- **Entrada:** Imágenes 1280x720 (configurable)
- **Salida:** Bounding boxes + clasificación

### Entrenamiento

El modelo fue entrenado con dataset personalizado de fresas. Para reentrenar:

```python
from ultralytics import YOLO

model = YOLO('yolov8n.pt')
results = model.train(data='fresas.yaml', epochs=100, imgsz=640)
```

## 📡 Protocolo de Comunicación

### Arduino → Pico W → Raspberry Pi 5

```
Estado IR = 0 (Blanco) → "0" → Carrito AVANZA
Estado IR = 1 (Negro)  → "1" → Carrito SE DETIENE → Procesamiento
```

### Comandos Serial

- `"0"` - Línea blanca detectada (movimiento)
- `"1"` - Línea negra detectada (detención y captura)
- `"ARDUINO_LISTO"` - Confirmación de inicio

## ☁️ Integración con Supabase

### Configuración

1. Crear proyecto en [Supabase](https://supabase.com)
2. Crear bucket llamado `fresas`
3. Obtener URL y API Key
4. Configurar variables en `.env`

### Estructura de Datos

```sql
-- Tabla de plantas
CREATE TABLE plantas (
  id SERIAL PRIMARY KEY,
  codigo_qr TEXT UNIQUE NOT NULL,
  campo INTEGER NOT NULL,
  fila INTEGER NOT NULL,
  posicion INTEGER NOT NULL,
  variedad TEXT,
  descripcion TEXT,
  created_at TIMESTAMP DEFAULT NOW()
);

-- Tabla de detecciones
CREATE TABLE detecciones (
  id SERIAL PRIMARY KEY,
  planta_id INTEGER REFERENCES plantas(id),
  fecha TIMESTAMP DEFAULT NOW(),
  maduras INTEGER,
  intermedias INTEGER,
  inmaduras INTEGER,
  total INTEGER,
  porcentaje_maduras FLOAT,
  recomendacion_cosecha TEXT,
  imagen_url TEXT
);
```

## 🌐 Sistema de Monitoreo Web

El proyecto incluye un **dashboard web interactivo** para visualizar y gestionar todos los datos del sistema de detección de fresas en tiempo real.

### 🔗 Repositorio del Dashboard

**URL:** [https://github.com/stephanorh/sistema_de_monitoreo_de_madurez_de_fresas.git](https://github.com/stephanorh/sistema_de_monitoreo_de_madurez_de_fresas.git)

### Características del Dashboard

#### 📊 Panel Principal (Dashboard)
- **KPIs en tiempo real:**
  - Total de plantas registradas
  - Detecciones realizadas hoy
  - Promedio de madurez general
  - Plantas listas para cosecha (≥60% madurez)
- **Resumen por campo:** Estadísticas agrupadas por cada campo de cultivo
- **Gráficos interactivos:**
  - Evolución de detecciones (últimos 7 días)
  - Distribución de madurez (maduras, intermedias, inmaduras)
- **Tabla de últimas detecciones:** Las 15 detecciones más recientes

#### 🌱 Gestión de Plantas
- Registro completo de plantas con códigos QR únicos
- Organización por campo, fila y posición
- Información de variedad y descripción
- Generación y descarga de códigos QR para identificación
- Búsqueda y filtrado por campo o código
- Edición y eliminación de registros

#### 📸 Historial de Detecciones
- Registro completo de todas las detecciones realizadas
- **Filtros avanzados:**
  - Por campo
  - Por código de planta
  - Por rango de fechas
- **Información detallada:**
  - Fecha y hora de detección
  - Ubicación (campo, fila, posición)
  - Cantidad de fresas (maduras, intermedias, inmaduras)
  - Porcentaje de madurez
  - Recomendación de cosecha
  - Enlace a imagen capturada

#### 🗺️ Mapa del Cultivo
- Visualización espacial de todos los campos
- Representación gráfica por fila y posición
- **Códigos de color según madurez:**
  - 🟢 Verde: Listo para cosecha (≥60%)
  - 🟡 Amarillo: Cosecha parcial (30-59%)
  - 🔵 Azul: Inmadura (<30%)
  - ⚪ Gris: Sin datos
- Vista filtrable por campo
- Información detallada al pasar el cursor

### Tecnologías del Dashboard

- **Frontend:** HTML5, CSS3, JavaScript (ES6+)
- **Base de datos:** Supabase (PostgreSQL)
- **Librerías:**
  - Supabase Client JS
  - Lucide Icons
  - QRCode.js
- **Características:**
  - Modo oscuro/claro
  - Diseño responsive (móvil/tablet/desktop)
  - Actualización en tiempo real
  - Sin frameworks (Vanilla JavaScript)

### Despliegue del Dashboard

#### Opción 1: Hosting Estático (Recomendado)

```bash
# El dashboard es 100% estático, se puede desplegar en:
# - GitHub Pages
# - Netlify
# - Vercel
# - Cualquier servidor web estático
```

**Para GitHub Pages:**
```bash
cd sistema_de_monitoreo_de_madurez_de_fresas
git add .
git commit -m "Deploy to GitHub Pages"
git push origin main
# Activar GitHub Pages en Settings → Pages → Source: main branch
```

#### Opción 2: Servidor Local

```bash
# Usando Python
python -m http.server 8000

# Usando Node.js
npx http-server

# Acceder a: http://localhost:8000
```

### Configuración del Dashboard

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/stephanorh/sistema_de_monitoreo_de_madurez_de_fresas.git
   cd sistema_de_monitoreo_de_madurez_de_fresas
   ```

2. **Configurar Supabase:**
   - Editar `app.js` con tus credenciales (líneas 6-7):
   ```javascript
   const SUPABASE_URL = "https://tu-proyecto.supabase.co";
   const SUPABASE_ANON_KEY = "tu-clave-publica";
   ```

3. **Abrir en navegador:**
   - Simplemente abrir `index.html` en cualquier navegador moderno
   - O usar un servidor local para mejor rendimiento

### Flujo Completo del Sistema

```
1. Carrito detecta fresa → Captura imagen
2. Raspberry Pi 5 procesa con YOLOv8
3. Lee código QR de la planta
4. Sube datos a Supabase (imagen + resultados)
5. Dashboard web se actualiza automáticamente
6. Usuario visualiza datos en tiempo real
```

### Capturas del Dashboard

El dashboard incluye:
- 🎨 Interfaz moderna y limpia
- 📱 Totalmente responsive
- 🌓 Modo oscuro/claro
- ⚡ Carga rápida (sin dependencias pesadas)
- 🔄 Sincronización en tiempo real con Supabase

## 🛠️ Desarrollo

### Dependencias Python

```
ultralytics      # YOLOv8
opencv-python    # Procesamiento de imágenes
numpy           # Operaciones numéricas
python-dotenv   # Variables de entorno
supabase        # Cliente de Supabase
pyserial        # Comunicación serial
```

### Estructura del Código

- **`listener_serial.py`**: Punto de entrada principal, escucha eventos del Arduino
- **`capture.py`**: Manejo de cámara y captura de imágenes
- **`modelo_fresas.py`**: Carga y ejecución del modelo YOLOv8
- **`qr_reader.py`**: Detección de códigos QR con OpenCV
- **`supabase_client.py`**: Operaciones de almacenamiento en nube
- **`settings.py`**: Centraliza configuración y variables de entorno

## 🐛 Troubleshooting

### Problemas Comunes

**Arduino no se comunica:**
- Verificar conexiones del Level Shifter
- Comprobar velocidad de baudios (9600)
- Revisar puerto serial correcto

**Cámara no detectada:**
```bash
# Listar dispositivos de video
ls /dev/video*

# Probar cámara
python -c "import cv2; print(cv2.VideoCapture(0).isOpened())"
```

**Error con Docker:**
```bash
# Verificar permisos de dispositivos
sudo chmod 666 /dev/video0
sudo chmod 666 /dev/ttyUSB0
```

**Modelo no carga:**
- Verificar que `best_fresas.pt` existe
- Comprobar versión de Ultralytics compatible
- Revisar logs de errores

## 📊 Rendimiento

- **Velocidad de inferencia:** ~30-50 FPS (Raspberry Pi 5)
- **Precisión del modelo:** Depende del entrenamiento
- **Tiempo de captura:** ~1-2 segundos por imagen
- **Latencia de comunicación:** <100ms entre dispositivos

## 🔒 Seguridad

- ⚠️ No incluir archivo `.env` en el repositorio
- ⚠️ Mantener API Keys de Supabase seguras
- ⚠️ Usar variables de entorno para credenciales
- ⚠️ Revisar permisos de bucket en Supabase

## 📝 Licencia

Este proyecto fue desarrollado como trabajo final para el curso de Robótica - Universidad ESAN.

## 👥 Autores

Proyecto desarrollado por estudiantes de la Universidad ESAN - Ciclo 7 - Robótica

## 📧 Contacto

Para dudas o consultas sobre el proyecto, contactar a través de la Universidad ESAN.

## 🙏 Agradecimientos

- Universidad ESAN - Facultad de Ingeniería
- Curso de Robótica - Ciclo 7
- Ultralytics (YOLOv8)
- Comunidad de OpenCV
- Supabase

---

**Versión:** 1.0  
**Fecha:** Diciembre 2024  
**Estado:** ✅ Producción
