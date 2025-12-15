"""
Configuración centralizada del asistente visual
"""
import os
from dataclasses import dataclass, field
from typing import Literal

@dataclass
class CameraConfig:
    """Configuración de la cámara"""
    resolution: tuple = (640, 480)  # Resolución reducida para eficiencia
    fps_capture: int = 30           # FPS de captura
    fps_processing: int = 30        # FPS de procesamiento (máxima fluidez)
    frame_buffer_size: int = 5      # Buffer aumentado para 30 FPS

@dataclass
class YOLOConfig:
    """Configuración de detección de objetos"""
    model_path: str = "models/yolov8n.pt"
    confidence_threshold: float = 0.4
    iou_threshold: float = 0.5
    device: str = "cpu"  # "cpu" o "cuda" si disponible
    half_precision: bool = True  # FP16 para optimización
    
    # Clases prioritarias para seguridad
    priority_classes: list = field(default_factory=lambda: [
        'person', 'car', 'truck', 'bicycle', 'motorcycle',
        'stairs', 'door', 'chair', 'bench', 'obstacle'
    ])

@dataclass
class OllamaConfig:
    """Configuración del modelo de lenguaje"""
    model_name: str = "llama3.2:3b"  # Modelo ligero
    base_url: str = "http://localhost:11434"
    temperature: float = 0.3  # Respuestas consistentes
    max_tokens: int = 100
    timeout: int = 5  # Segundos
    
    # Sistema de prompts
    system_prompt: str = """Eres un asistente de navegación para personas ciegas.
REGLAS ESTRICTAS:
1. Máximo 2 frases cortas
2. Menciona SOLO objetos relevantes para movilidad
3. Incluye distancia y dirección
4. USA SOLO ESPAÑOL. NO USES PALABRAS EN INGLÉS. Traduce todo.
5. Prioriza seguridad sobre detalles
FORMATO:
[Objeto en español] a [distancia] [dirección]. [Acción recomendada si necesaria].
EJEMPLOS:
- "Persona a 2 metros frente a ti."
- "Escalera a la izquierda, 1 metro. Ten cuidado."
- "Puerta abierta a la derecha."
- "Camino despejado." """

@dataclass
class AudioConfig:
    """Configuración de retroalimentación auditiva"""
    engine: Literal["pyttsx3", "gtts"] = "pyttsx3"
    language: str = "es"
    rate: int = 180  # Palabras por minuto
    volume: float = 0.9
    
    # Alertas de proximidad
    proximity_alert_distance: float = 1.5  # metros
    alert_sound_path: str = "assets/beep.wav"
    enable_vibration: bool = True

@dataclass
class PerformanceConfig:
    """Configuración de rendimiento y batería"""
    mode: Literal["local", "server", "hybrid"] = "local"
    server_url: str = "http://192.168.1.100:8000"
    
    # Optimización de batería
    min_time_between_descriptions: float = 1.0  # segundos (reducido para 30 FPS)
    adaptive_fps: bool = True  # Reduce FPS si batería baja
    battery_save_threshold: int = 20  # % batería
    
    # Privacidad
    save_frames: bool = False
    encrypt_transmission: bool = True

@dataclass
class AppConfig:
    """Configuración global de la aplicación"""
    camera: CameraConfig = field(default_factory=CameraConfig)
    yolo: YOLOConfig = field(default_factory=YOLOConfig)
    ollama: OllamaConfig = field(default_factory=OllamaConfig)
    audio: AudioConfig = field(default_factory=AudioConfig)
    performance: PerformanceConfig = field(default_factory=PerformanceConfig)
    
    # Logging
    log_level: str = "INFO"
    log_file: str = "logs/visual_assistant.log"

# Instancia global
config = AppConfig()

# Función para cargar desde archivo
def load_config(config_path: str = "config.yaml"):
    """Carga configuración desde archivo YAML"""
    import yaml
    try:
        with open(config_path, 'r') as f:
            data = yaml.safe_load(f)
            # Actualizar config con valores del archivo
            # (implementación simplificada)
            return AppConfig(**data)
    except FileNotFoundError:
        print("⚠️  Usando configuración por defecto")
        return config
