# Guía de Instalación - Asistente Visual

## 📋 Índice

1. [Requisitos del Sistema](#requisitos)
2. [Instalación en PC/Laptop](#instalación-pc)
3. [Instalación en Android (Termux)](#instalación-android)
4. [Instalación en Raspberry Pi](#instalación-raspberry-pi)
5. [Configuración de Ollama](#configuración-ollama)
6. [Pruebas y Calibración](#pruebas)
7. [Solución de Problemas](#troubleshooting)

---

## 🖥️ Requisitos del Sistema

### Mínimos
- **CPU**: Dual-core 1.5 GHz o superior
- **RAM**: 4 GB
- **Almacenamiento**: 2 GB libres
- **Cámara**: Cualquier webcam o cámara de smartphone
- **Python**: 3.8 o superior

### Recomendados
- **CPU**: Quad-core 2.0 GHz
- **RAM**: 8 GB
- **GPU**: Opcional (acelera YOLO)
- **Almacenamiento**: 5 GB (para modelos)

---

## 💻 Instalación en PC/Laptop

### Paso 1: Clonar Repositorio

```bash
git clone https://github.com/tu-repo/visual-assistant.git
cd visual-assistant
```

### Paso 2: Crear Entorno Virtual

```bash
# Linux/Mac
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

### Paso 3: Instalar Dependencias

```bash
# Actualizar pip
pip install --upgrade pip

# Instalar dependencias principales
pip install -r requirements.txt
```

**requirements.txt:**
```
ultralytics>=8.0.0
opencv-python>=4.8.0
pyttsx3>=2.90
requests>=2.31.0
pyyaml>=6.0
numpy>=1.24.0
fastapi>=0.104.0
uvicorn>=0.24.0
python-multipart>=0.0.6
cryptography>=41.0.0
```

### Paso 4: Descargar Modelo YOLO

```bash
# El modelo se descarga automáticamente al primer uso
# O descargarlo manualmente:
python -c "from ultralytics import YOLO; YOLO('yolov8n.pt')"
```

### Paso 5: Instalar Ollama

**Linux:**
```bash
curl https://ollama.ai/install.sh | sh
```

**Mac:**
```bash
brew install ollama
```

**Windows:**
1. Descargar desde: https://ollama.ai/download
2. Ejecutar instalador
3. Verificar: `ollama --version`

### Paso 6: Descargar Modelo de Lenguaje

```bash
# Modelo ligero (recomendado para móviles)
ollama pull llama3.2:1b

# Modelo estándar (mejor calidad)
ollama pull llama3.2:3b
```

### Paso 7: Iniciar Ollama

```bash
# Terminal 1: Iniciar servidor Ollama
ollama serve
```

### Paso 8: Ejecutar Aplicación

```bash
# Terminal 2: Iniciar asistente
python app/main.py

# Con opciones
python app/main.py --mode local --camera 0
```

---

## 📱 Instalación en Android (Termux)

### Paso 1: Instalar Termux

1. Descargar **Termux** desde F-Droid (NO usar Google Play)
   - F-Droid: https://f-droid.org/
2. Instalar **Termux:API** también

### Paso 2: Actualizar Termux

```bash
pkg update && pkg upgrade -y
```

### Paso 3: Instalar Dependencias del Sistema

```bash
# Python y herramientas básicas
pkg install python python-pip git clang cmake

# OpenCV (puede tardar)
pkg install opencv-python

# Audio
pkg install pulseaudio portaudio

# Permisos
termux-setup-storage
```

### Paso 4: Clonar e Instalar

```bash
cd ~
git clone https://github.com/tu-repo/visual-assistant.git
cd visual-assistant

# Instalar dependencias móviles
pip install -r requirements_mobile.txt
```

**requirements_mobile.txt:**
```
ultralytics
opencv-python
pyttsx3
requests
pyyaml
numpy
jnius  # Para interactuar con Android
```

### Paso 5: Configurar Permisos de Cámara

```bash
# Listar cámaras disponibles
termux-camera-info

# Probar cámara
termux-camera-photo test.jpg
```

### Paso 6: Opciones para Ollama

**Opción A: Servidor Remoto (Recomendado)**

Configurar para usar servidor Ollama en PC/Raspberry Pi:

```bash
# Editar config.yaml
nano config.yaml

# Cambiar:
ollama:
  base_url: "http://192.168.1.100:11434"  # IP de tu PC/RPi
```

**Opción B: Ollama Local (Experimental)**

```bash
# Ollama no tiene versión oficial para Termux
# Alternativa: usar servidor web básico con modelos cuantizados
```

### Paso 7: Ejecutar

```bash
python app/main.py --mode hybrid --camera 0
```

---

## 🥧 Instalación en Raspberry Pi

### Preparación

**Hardware Recomendado:**
- Raspberry Pi 4 (4GB+ RAM)
- Tarjeta SD 32GB+ (Clase 10)
- Cámara Pi o USB webcam
- Fuente 5V 3A

### Paso 1: Instalar Raspberry Pi OS

```bash
# Usar Raspberry Pi Imager
# Elegir: Raspberry Pi OS (64-bit) Lite
```

### Paso 2: Configuración Inicial

```bash
# SSH activado
# Usuario: pi
# Contraseña: [tu contraseña]

# Actualizar sistema
sudo apt update && sudo apt upgrade -y
```

### Paso 3: Instalar Dependencias

```bash
# Python y herramientas
sudo apt install -y python3-pip python3-opencv git

# Librerías de visión
sudo apt install -y libopencv-dev python3-opencv

# Audio TTS
sudo apt install -y espeak portaudio19-dev

# Build tools
sudo apt install -y build-essential cmake
```

### Paso 4: Instalar Ultralytics YOLO

```bash
# Versión optimizada para ARM
pip3 install ultralytics --no-deps
pip3 install opencv-python numpy pyyaml
```

### Paso 5: Instalar Ollama (ARM64)

```bash
# Ollama para Raspberry Pi
curl https://ollama.ai/install.sh | sh

# Verificar
ollama --version

# Descargar modelo pequeño
ollama pull llama3.2:1b
```

### Paso 6: Clonar e Instalar App

```bash
cd ~
git clone https://github.com/tu-repo/visual-assistant.git
cd visual-assistant

pip3 install -r requirements.txt
```

### Paso 7: Configurar como Servidor

```bash
# Modo servidor para procesar frames de móviles
python3 server/api_server.py

# O configurar autostart
sudo nano /etc/systemd/system/visual-assistant.service
```

**visual-assistant.service:**
```ini
[Unit]
Description=Visual Assistant API Server
After=network.target

[Service]
Type=simple
User=pi
WorkingDirectory=/home/pi/visual-assistant
ExecStart=/usr/bin/python3 /home/pi/visual-assistant/server/api_server.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

```bash
# Activar servicio
sudo systemctl enable visual-assistant
sudo systemctl start visual-assistant

# Ver logs
sudo journalctl -u visual-assistant -f
```

### Paso 8: Prueba

```bash
# Verificar servidor
curl http://localhost:8000/health

# Desde otro dispositivo en la red
curl http://[IP-RASPBERRY-PI]:8000/health
```

---

## 🤖 Configuración de Ollama

### Modelos Disponibles

```bash
# Listar modelos instalados
ollama list

# Información del modelo
ollama show llama3.2:1b
```

### Modelos Recomendados por Dispositivo

| Dispositivo | Modelo | RAM | Velocidad |
|-------------|--------|-----|-----------|
| Smartphone | llama3.2:1b | 2GB | Rápido |
| Tablet | llama3.2:3b | 4GB | Medio |
| Laptop | llama3:8b | 8GB | Óptimo |
| PC Desktop | llama3:13b | 16GB | Excelente |

### Optimizar Ollama

```bash
# Configurar variables de entorno
export OLLAMA_NUM_PARALLEL=1
export OLLAMA_MAX_LOADED_MODELS=1
export OLLAMA_NUM_GPU=0  # Desactivar GPU si no tienes

# Reiniciar
ollama serve
```

### Prompts Optimizados

Editar `models/prompts/scene_description.txt`:

```
Eres un asistente de navegación para personas ciegas.

REGLAS ESTRICTAS:
1. Máximo 2 frases cortas
2. Menciona SOLO objetos relevantes para movilidad
3. Incluye distancia y dirección
4. Usa lenguaje claro y natural
5. Prioriza seguridad sobre detalles

FORMATO:
[Objeto] a [distancia] [dirección]. [Acción recomendada si necesaria].

EJEMPLOS:
- "Persona a 2 metros frente a ti."
- "Escalera a la izquierda, 1 metro. Ten cuidado."
- "Puerta abierta a la derecha."
- "Camino despejado."
```

---

## 🧪 Pruebas y Calibración

### 1. Probar Cámara

```bash
python tests/test_camera.py
```

```python
# tests/test_camera.py
from core.camera_handler import CameraHandler

with CameraHandler() as camera:
    for i in range(10):
        frame = camera.read()
        if frame is not None:
            print(f"✅ Frame {i}: {frame.shape}")
```

### 2. Probar YOLO

```bash
python tests/test_detector.py
```

### 3. Probar Ollama

```bash
curl http://localhost:11434/api/generate -d '{
  "model": "llama3.2:1b",
  "prompt": "Describe brevemente: persona frente a cámara",
  "stream": false
}'
```

### 4. Calibrar Distancias

```python
from utils.distance_estimator import CameraCalibrator

calibrator = CameraCalibrator()

# Colocar objeto conocido a distancia conocida
# Ejemplo: persona (0.5m ancho) a 2 metros
calibrator.add_measurement(
    known_distance=2.0,
    known_width=0.5,
    pixel_width=150  # Medir en pantalla
)

focal_length = calibrator.get_focal_length()
print(f"Focal length: {focal_length}")
```

### 5. Prueba Completa

```bash
python app/main.py --debug
```

---

## 🔧 Solución de Problemas

### Problema: Ollama no responde

```bash
# Verificar que está corriendo
ps aux | grep ollama

# Reiniciar
pkill ollama
ollama serve &

# Verificar puerto
netstat -tlnp | grep 11434
```

### Problema: Cámara no detectada

```bash
# Listar dispositivos de video
ls -l /dev/video*

# Probar diferentes IDs
python -c "import cv2; print(cv2.VideoCapture(0).isOpened())"
python -c "import cv2; print(cv2.VideoCapture(1).isOpened())"
```

### Problema: YOLO muy lento

```python
# Usar modelo más pequeño
config.yolo.model_path = "yolov8n.pt"  # Nano

# Reducir resolución
config.camera.resolution = (320, 240)

# Reducir FPS
config.camera.fps_processing = 2
```

### Problema: Sin audio

```bash
# Linux - verificar PulseAudio
pulseaudio --check
pulseaudio --start

# Probar TTS
python -c "import pyttsx3; engine = pyttsx3.init(); engine.say('Hola'); engine.runAndWait()"
```

### Problema: Batería se agota rápido

```python
# Activar modo ahorro extremo
from utils.battery_optimizer import BatteryOptimizer

optimizer = BatteryOptimizer()
optimizer.update_battery_status(15, is_charging=False)
```

---

## 📚 Recursos Adicionales

- **Documentación YOLO**: https://docs.ultralytics.com
- **Documentación Ollama**: https://github.com/ollama/ollama
- **OpenCV Tutorials**: https://docs.opencv.org/4.x/d6/d00/tutorial_py_root.html
- **Accesibilidad en Android**: https://developer.android.com/guide/topics/ui/accessibility

---

## 🆘 Soporte

- **Issues**: [GitHub Issues](https://github.com/tu-repo/visual-assistant/issues)
- **Discord**: [Comunidad](https://discord.gg/tu-servidor)
- **Email**: soporte@tudominio.com
