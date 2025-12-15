#!/usr/bin/env python3
"""
Test para verificar si la cámara se libera correctamente
"""

import cv2
import time
import sys

def test_camera_release():
    print("🧪 Test de liberación de cámara")
    print("="*50)
    
    # Verificar cámaras disponibles
    for i in range(3):
        cap = cv2.VideoCapture(i)
        if cap.isOpened():
            print(f"✅ Cámara {i} disponible")
            cap.release()
        else:
            print(f"❌ Cámara {i} no disponible")
    
    print("\n🎥 Iniciando cámara 0...")
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("❌ No se pudo abrir la cámara")
        return
    
    print("✅ Cámara abierta")
    print("🔴 LED de la cámara debería estar ENCENDIDO")
    
    # Capturar unos frames
    for i in range(5):
        ret, frame = cap.read()
        if ret:
            print(f"📸 Frame {i+1} capturado: {frame.shape}")
        time.sleep(0.5)
    
    print("\n🛑 Liberando cámara...")
    cap.release()
    cap = None  # Eliminar referencia
    
    print("✅ Cámara liberada")
    print("🔴 LED de la cámara debería estar APAGADO")
    
    # Forzar garbage collection
    import gc
    gc.collect()
    
    print("\n🔍 Verificando que la cámara esté realmente liberada...")
    time.sleep(2)
    
    # Intentar abrir de nuevo
    cap2 = cv2.VideoCapture(0)
    if cap2.isOpened():
        print("✅ Cámara se puede abrir nuevamente (buena señal)")
        cap2.release()
    else:
        print("⚠️  La cámara no se puede abrir (puede estar ocupada)")
    
    print("\n🏁 Test completado")

if __name__ == "__main__":
    try:
        test_camera_release()
    except KeyboardInterrupt:
        print("\n🛑 Test interrumpido")
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        # Asegurar que todo esté liberado
        cv2.destroyAllWindows()
        import gc
        gc.collect()
