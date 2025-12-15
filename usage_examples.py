"""
Ejemplos de uso del asistente visual
"""

import signal
import sys
import atexit

# ============================================================================
# EJEMPLO 1: Uso Básico Local
# ============================================================================

def example_basic_local():
    """Ejemplo más simple: todo local"""
    from core.camera_handler import CameraHandler
    from core.object_detector import ObjectDetector
    from core.language_processor import LanguageProcessor
    from core.audio_feedback import AudioFeedback
    import time
    
    print("🚀 Ejemplo 1: Uso Básico Local\n")
    
    # Inicializar componentes
    camera = CameraHandler()
    detector = ObjectDetector()
    language_processor = LanguageProcessor()
    audio = AudioFeedback()
    
    # Mensaje inicial
    audio.speak("Asistente visual iniciado")
    
    camera.start()
    
    try:
        for _ in range(30):  # 30 iteraciones
            # Capturar frame
            frame = camera.read()
            if frame is None:
                continue
            
            # Detectar objetos
            detections = detector.detect(frame)
            
            if detections:
                # Filtrar relevantes
                relevant = detector.filter_relevant(detections)
                
                if relevant:
                    # Generar descripción
                    description = language_processor.generate_description(relevant)
                    
                    if description:
                        # Reproducir
                        audio.speak(description)
                        print(f"🗣️  {description}\n")
            
            time.sleep(2)  # Pausa entre descripciones
            
    except KeyboardInterrupt:
        print("\n🛑 Detenido por usuario")
    finally:
        camera.stop()
        audio.speak("Asistente desactivado")


# ============================================================================
# EJEMPLO 2: Modo Cliente-Servidor
# ============================================================================

def example_client_server():
    """Cliente que envía frames a servidor remoto"""
    import requests
    import cv2
    import base64
    from core.camera_handler import CameraHandler
    from core.audio_feedback import AudioFeedback
    import time
    
    print("🚀 Ejemplo 2: Modo Cliente-Servidor\n")
    
    SERVER_URL = "http://192.168.1.100:8000"  # Cambiar por tu servidor
    
    camera = CameraHandler()
    audio = AudioFeedback()
    
    camera.start()
    
    try:
        while True:
            frame = camera.read()
            if frame is None:
                continue
            
            # Codificar frame
            _, buffer = cv2.imencode('.jpg', frame, [cv2.IMWRITE_JPEG_QUALITY, 70])
            frame_b64 = base64.b64encode(buffer).decode('utf-8')
            
            # Enviar a servidor
            try:
                response = requests.post(
                    f"{SERVER_URL}/process",
                    json={'frame': frame_b64},
                    timeout=3
                )
                
                if response.status_code == 200:
                    data = response.json()
                    description = data.get('description')
                    
                    if description:
                        audio.speak(description)
                        print(f"🗣️  {description}")
                        print(f"⏱️  Procesado en: {data['processing_time']:.2f}s\n")
                
            except requests.RequestException as e:
                print(f"⚠️  Error de conexión: {e}")
            
            time.sleep(2)
            
    except KeyboardInterrupt:
        print("\n🛑 Detenido")
    finally:
        camera.stop()


# ============================================================================
# EJEMPLO 3: Con Optimización de Batería
# ============================================================================

def example_battery_optimized():
    """Ejemplo con gestión de batería"""
    from core.camera_handler import AdaptiveCameraHandler
    from core.object_detector import ObjectDetector
    from core.language_processor import AdaptiveLanguageProcessor
    from core.audio_feedback import AudioFeedback
    from utils.battery_optimizer import BatteryOptimizer
    import time
    
    print("🚀 Ejemplo 3: Optimizado para Batería\n")
    
    # Componentes
    camera = AdaptiveCameraHandler()
    detector = ObjectDetector()
    language_processor = AdaptiveLanguageProcessor()
    audio = AudioFeedback()
    battery_optimizer = BatteryOptimizer()
    
    camera.start()
    
    # Simular nivel de batería
    battery_level = 100
    
    try:
        iteration = 0
        while iteration < 50:
            iteration += 1
            
            # Simular descarga de batería
            battery_level -= 2
            battery_optimizer.update_battery_status(battery_level)
            camera.update_battery(battery_level)
            
            # Verificar si se debe procesar frame
            if not battery_optimizer.should_process_frame():
                time.sleep(0.1)
                continue
            
            frame = camera.read()
            if frame is None:
                continue
            
            # Detectar
            detections = detector.detect(frame)
            relevant = detector.filter_relevant(detections)
            
            if relevant:
                # Verificar si se debe llamar a Ollama
                if battery_optimizer.should_call_ollama(
                    language_processor.last_description_time
                ):
                    description = language_processor.generate_description(relevant)
                    
                    if description:
                        audio.speak(description)
                        print(f"🗣️  {description}")
                        print(f"🔋 Batería: {battery_level}%\n")
            
            time.sleep(1)
            
            # Mostrar stats cada 10 iteraciones
            if iteration % 10 == 0:
                battery_optimizer.print_stats()
        
    except KeyboardInterrupt:
        print("\n🛑 Detenido")
    finally:
        camera.stop()
        battery_optimizer.print_stats()


# ============================================================================
# EJEMPLO 4: Testing de Componentes
# ============================================================================

def test_all_components():
    """Prueba todos los componentes individualmente"""
    print("🧪 PRUEBA DE COMPONENTES\n")
    print("="*60)
    
    # 1. Test Cámara
    print("\n1️⃣  Probando cámara...")
    try:
        from core.camera_handler import CameraHandler
        camera = CameraHandler()
        camera.start()
        
        for i in range(5):
            frame = camera.read()
            if frame is not None:
                print(f"   ✅ Frame {i}: {frame.shape}")
            else:
                print(f"   ❌ Frame {i}: None")
        
        camera.stop()
        print("   ✅ Cámara OK")
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    # 2. Test YOLO
    print("\n2️⃣  Probando detector YOLO...")
    try:
        from core.object_detector import ObjectDetector
        import numpy as np
        
        detector = ObjectDetector()
        
        # Frame de prueba (negro)
        test_frame = np.zeros((480, 640, 3), dtype=np.uint8)
        
        detections = detector.detect(test_frame)
        print(f"   ✅ Detecciones: {len(detections)}")
        print("   ✅ Detector OK")
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    # 3. Test Ollama
    print("\n3️⃣  Probando Ollama...")
    try:
        from core.language_processor import LanguageProcessor
        
        processor = LanguageProcessor()
        
        # Detección de prueba
        test_detection = [{
            'class': 'person',
            'distance': 2.0,
            'position': 'frente',
            'priority': 'alta'
        }]
        
        description = processor.generate_description(test_detection)
        print(f"   ✅ Descripción: {description}")
        print("   ✅ Ollama OK")
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    # 4. Test Audio
    print("\n4️⃣  Probando TTS...")
    try:
        from core.audio_feedback import AudioFeedback
        
        audio = AudioFeedback()
        audio.speak("Prueba de audio")
        print("   ✅ Audio OK")
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    print("\n" + "="*60)
    print("✅ Pruebas completadas\n")


# ============================================================================
# EJEMPLO 5: Calibración de Distancias
# ============================================================================

def calibrate_camera():
    """Asistente de calibración de distancias"""
    from utils.distance_estimator import CameraCalibrator
    from core.camera_handler import CameraHandler
    from core.object_detector import ObjectDetector
    import cv2
    
    print("📏 CALIBRACIÓN DE DISTANCIAS\n")
    print("="*60)
    print("Instrucciones:")
    print("1. Coloca un objeto de ancho conocido")
    print("2. Múevelo a diferentes distancias")
    print("3. Presiona ESPACIO para capturar medición")
    print("4. Presiona Q para terminar")
    print("="*60 + "\n")
    
    camera = CameraHandler()
    detector = ObjectDetector()
    calibrator = CameraCalibrator()
    
    camera.start()
    
    # Ancho conocido (por defecto: persona = 0.5m)
    known_width = float(input("Ancho del objeto en metros (ej: 0.5): ") or "0.5")
    
    print("\nPresiona ESPACIO para capturar, Q para salir\n")
    
    try:
        while True:
            frame = camera.read()
            if frame is None:
                continue
            
            # Detectar
            detections = detector.detect(frame)
            
            # Dibujar detecciones
            display_frame = frame.copy()
            for det in detections:
                x1, y1, x2, y2 = map(int, det['bbox'])
                cv2.rectangle(display_frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                
                label = f"{det['class']}: {x2-x1}px"
                cv2.putText(display_frame, label, (x1, y1-10),
                          cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
            
            # Mostrar
            cv2.imshow('Calibración', display_frame)
            
            key = cv2.waitKey(1) & 0xFF
            
            if key == ord(' ') and detections:
                # Capturar medición
                distance = float(input("\nDistancia real en metros: "))
                pixel_width = detections[0]['bbox'][2] - detections[0]['bbox'][0]
                
                calibrator.add_measurement(distance, known_width, pixel_width)
                print("✅ Medición agregada\n")
            
            elif key == ord('q'):
                break
    
    finally:
        camera.stop()
        cv2.destroyAllWindows()
        
        # Resultado
        focal_length = calibrator.get_focal_length()
        print(f"\n📊 Resultado: focal_length = {focal_length:.1f} píxeles")
        print(f"   Agregar a config.py: FOCAL_LENGTH = {focal_length:.1f}")


# ============================================================================
# EJEMPLO 6: Demo con Visualización (Debug)
# ============================================================================

def demo_with_visualization():
    """Demo con ventana de visualización para debugging"""
    from core.camera_handler import CameraHandler
    from core.object_detector import ObjectDetector, draw_detections
    from core.language_processor import LanguageProcessor
    from core.audio_feedback import AudioFeedback
    import cv2
    import time
    
    print("🎬 DEMO CON VISUALIZACIÓN\n")
    
    camera = CameraHandler()
    detector = ObjectDetector()
    language_processor = LanguageProcessor()
    audio = AudioFeedback()
    
    camera.start()
    last_description_time = 0
    
    try:
        while True:
            frame = camera.read()
            if frame is None:
                continue
            
            # Detectar
            detections = detector.detect(frame)
            relevant = detector.filter_relevant(detections)
            
            # Dibujar
            display_frame = draw_detections(frame.copy(), relevant)
            
            # Descripción periódica
            current_time = time.time()
            if relevant and current_time - last_description_time > 3:
                description = language_processor.generate_description(relevant)
                if description:
                    audio.speak(description, priority='normal')
                    
                    # Mostrar en frame
                    y_offset = 30
                    for line in description.split('.'):
                        if line.strip():
                            cv2.putText(display_frame, line.strip(), (10, y_offset),
                                      cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
                            y_offset += 30
                    
                    last_description_time = current_time
            
            # Info
            fps = camera.get_fps()
            cv2.putText(display_frame, f"FPS: {fps:.1f}", (10, display_frame.shape[0]-10),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
            
            # Mostrar
            cv2.imshow('Asistente Visual - Demo', display_frame)
            
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
    
    finally:
        camera.stop()
        cv2.destroyAllWindows()


# ============================================================================
# MENÚ PRINCIPAL
# ============================================================================

def main():
    """Menú de ejemplos"""
    print("""
    ╔══════════════════════════════════════════╗
    ║     EJEMPLOS - ASISTENTE VISUAL         ║
    ╚══════════════════════════════════════════╝
    
    1. Uso básico local
    2. Modo cliente-servidor
    3. Optimizado para batería
    4. Probar componentes
    5. Calibrar distancias
    6. Demo con visualización
    
    0. Salir
    """)
    
    choice = input("Selecciona una opción: ")
    
    examples = {
        '1': example_basic_local,
        '2': example_client_server,
        '3': example_battery_optimized,
        '4': test_all_components,
        '5': calibrate_camera,
        '6': demo_with_visualization,
        '0': lambda: exit(0),  # Opción para salir
    }
    
    example = examples.get(choice)
    if example:
        print("\n" + "="*60 + "\n")
        example()
    else:
        print("Opción no válida")


if __name__ == "__main__":
    main()
