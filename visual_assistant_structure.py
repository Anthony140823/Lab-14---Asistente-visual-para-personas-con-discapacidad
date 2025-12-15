"""
Estructura del Proyecto: Asistente Visual para Discapacidad Visual

visual_assistant/
│
├── app/
│   ├── __init__.py
│   ├── main.py                 # Punto de entrada principal
│   ├── config.py               # Configuraciones globales
│   └── ui/
│       ├── __init__.py
│       └── mobile_interface.py # Interfaz táctil simple
│
├── core/
│   ├── __init__.py
│   ├── camera_handler.py       # Captura y preprocesamiento
│   ├── object_detector.py      # Integración YOLOv8
│   ├── scene_analyzer.py       # Análisis de relevancia
│   ├── language_processor.py   # Integración Ollama
│   └── audio_feedback.py       # TTS y alertas sonoras
│
├── models/
│   ├── yolov8n.pt             # Modelo YOLO nano
│   └── prompts/
│       └── scene_description.txt
│
├── utils/
│   ├── __init__.py
│   ├── distance_estimator.py  # Cálculo de distancias
│   ├── priority_filter.py     # Filtrado de objetos relevantes
│   └── battery_optimizer.py   # Gestión de energía
│
├── server/                     # Modo cliente-servidor (opcional)
│   ├── api_server.py
│   └── websocket_handler.py
│
├── tests/
│   ├── test_detector.py
│   └── test_audio.py
│
├── requirements.txt
├── requirements_mobile.txt     # Dependencias ligeras
└── README.md

CONFIGURACIONES CLAVE:
----------------------

1. Modo Local (Todo en móvil):
   - YOLOv8n cuantizado (INT8)
   - Ollama con Llama3:1B
   - Procesamiento @ 5 FPS
   - Batería: 2-3 horas

2. Modo Cliente-Servidor:
   - Móvil: Captura + UI
   - Servidor: YOLO + Ollama
   - Latencia: ~200-500ms
   - Batería: 4-6 horas

3. Modo Híbrido:
   - YOLO local (detección rápida)
   - Ollama remoto (descripciones detalladas)
   - Balance latencia/batería
"""
