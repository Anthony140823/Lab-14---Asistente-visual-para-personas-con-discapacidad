#!/usr/bin/env python3
"""
Test para ajustar y probar diferentes FPS
"""

import cv2
import time
from core.camera_handler import CameraHandler

def test_fps_performance():
    print("🎯 Test de rendimiento de FPS")
    print("="*50)
    
    camera = CameraHandler()
    camera.start()
    
    fps_values = [5, 10, 15, 20, 30]
    
    try:
        for fps in fps_values:
            print(f"\n⚡ Probando {fps} FPS...")
            camera.set_fps(fps)
            
            # Medir durante 5 segundos
            start_time = time.time()
            frame_count = 0
            
            while time.time() - start_time < 5:
                frame = camera.read()
                if frame is not None:
                    frame_count += 1
                time.sleep(0.01)
            
            actual_fps = frame_count / 5
            print(f"📊 FPS reales: {actual_fps:.1f}")
            print(f"📊 Frames procesados: {frame_count}")
            
            time.sleep(1)
    
    except KeyboardInterrupt:
        print("\n🛑 Test interrumpido")
    finally:
        camera.force_release()
        print("✅ Test completado")

if __name__ == "__main__":
    test_fps_performance()
