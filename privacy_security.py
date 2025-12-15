"""
Implementación de medidas de privacidad y seguridad
"""
import hashlib
import hmac
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2
import os
import time

class PrivacyManager:
    """Gestión de privacidad de datos"""
    
    def __init__(self):
        self.encryption_enabled = True
        self.anonymize_data = True
        self.save_frames = False  # Nunca guardar frames por defecto
        
    def anonymize_detections(self, detections):
        """
        Anonimiza información sensible en detecciones
        
        - Remueve caras específicas
        - Elimina identificadores únicos
        - Mantiene solo información de navegación
        """
        anonymized = []
        
        for det in detections:
            # Filtrar información sensible
            safe_det = {
                'class': det['class'],
                'distance': det['distance'],
                'position': det['position'],
                'priority': det.get('priority', 'normal')
            }
            
            # NO incluir bbox exactos (pueden reconstruir caras)
            # NO incluir confianza exacta
            
            anonymized.append(safe_det)
        
        return anonymized
    
    def blur_faces(self, frame):
        """Difumina caras en el frame (si se necesita guardar)"""
        import cv2
        
        # Detector de caras
        face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        )
        
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)
        
        # Difuminar cada cara
        for (x, y, w, h) in faces:
            face_region = frame[y:y+h, x:x+w]
            blurred_face = cv2.GaussianBlur(face_region, (99, 99), 30)
            frame[y:y+h, x:x+w] = blurred_face
        
        return frame
    
    def secure_hash(self, data: str) -> str:
        """Genera hash seguro de datos"""
        return hashlib.sha256(data.encode()).hexdigest()


class DataEncryption:
    """Cifrado de datos en tránsito"""
    
    def __init__(self, password: str = None):
        """
        Inicializa cifrado con contraseña
        
        Si no se provee contraseña, genera una automáticamente
        """
        if password:
            self.key = self._derive_key(password)
        else:
            self.key = Fernet.generate_key()
        
        self.cipher = Fernet(self.key)
    
    def _derive_key(self, password: str) -> bytes:
        """Deriva clave de cifrado desde contraseña"""
        kdf = PBKDF2(
            algorithm=hashes.SHA256(),
            length=32,
            salt=b'visual_assistant_salt',  # Usar salt único por instalación
            iterations=100000,
        )
        return kdf.derive(password.encode())
    
    def encrypt(self, data: bytes) -> bytes:
        """Cifra datos"""
        return self.cipher.encrypt(data)
    
    def decrypt(self, encrypted_data: bytes) -> bytes:
        """Descifra datos"""
        return self.cipher.decrypt(encrypted_data)
    
    def encrypt_frame(self, frame):
        """Cifra un frame antes de transmitirlo"""
        import cv2
        
        # Codificar frame
        _, buffer = cv2.imencode('.jpg', frame)
        
        # Cifrar
        encrypted = self.encrypt(buffer.tobytes())
        
        return encrypted


class SecureTransmission:
    """Transmisión segura cliente-servidor"""
    
    def __init__(self, api_key: str = None):
        self.api_key = api_key or self._generate_api_key()
        self.session_id = None
        
    def _generate_api_key(self) -> str:
        """Genera API key única"""
        return hashlib.sha256(
            f"{time.time()}{os.urandom(32)}".encode()
        ).hexdigest()
    
    def create_session(self) -> str:
        """Crea sesión segura"""
        self.session_id = hashlib.sha256(
            f"{self.api_key}{time.time()}".encode()
        ).hexdigest()
        
        return self.session_id
    
    def sign_request(self, data: dict) -> str:
        """Firma petición con HMAC"""
        message = str(data).encode()
        signature = hmac.new(
            self.api_key.encode(),
            message,
            hashlib.sha256
        ).hexdigest()
        
        return signature
    
    def verify_signature(self, data: dict, signature: str) -> bool:
        """Verifica firma de petición"""
        expected = self.sign_request(data)
        return hmac.compare_digest(expected, signature)


class ConsentManager:
    """Gestión de consentimiento del usuario"""
    
    def __init__(self):
        self.consents = {
            'camera_access': False,
            'data_processing': False,
            'remote_processing': False,
            'analytics': False,
        }
        
    def request_consent(self, consent_type: str) -> bool:
        """
        Solicita consentimiento al usuario
        
        En una app real, esto mostraría un diálogo
        """
        print(f"\n🔒 SOLICITUD DE PERMISO")
        print(f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
        
        messages = {
            'camera_access': """
            Esta app necesita acceso a la cámara para:
            - Detectar objetos en tu entorno
            - Ayudarte a navegar con seguridad
            
            Los frames NO se guardan.
            """,
            'data_processing': """
            Procesamiento de datos:
            - Las imágenes se procesan LOCALMENTE
            - No se envían a servidores externos
            - No se almacenan datos personales
            """,
            'remote_processing': """
            Procesamiento remoto (opcional):
            - Mejora la velocidad en dispositivos lentos
            - Los frames se cifran antes de enviar
            - Se procesan y eliminan inmediatamente
            - No se almacenan en el servidor
            """,
            'analytics': """
            Analíticas de uso:
            - Ayuda a mejorar la app
            - Datos anónimos y agregados
            - Puedes desactivarlo en cualquier momento
            """
        }
        
        print(messages.get(consent_type, ""))
        print(f"¿Otorgas este permiso? (s/n): ", end="")
        
        # En producción, usar diálogo visual accesible
        response = input().lower()
        
        granted = response == 's'
        self.consents[consent_type] = granted
        
        return granted
    
    def has_consent(self, consent_type: str) -> bool:
        """Verifica si el usuario ha dado consentimiento"""
        return self.consents.get(consent_type, False)
    
    def revoke_consent(self, consent_type: str):
        """Revoca consentimiento"""
        self.consents[consent_type] = False
        print(f"✅ Permiso '{consent_type}' revocado")


# Políticas de retención de datos
class DataRetentionPolicy:
    """Políticas de retención y eliminación de datos"""
    
    RETENTION_PERIODS = {
        'frames': 0,           # Nunca guardar
        'detections': 0,       # No persistir
        'descriptions': 0,     # No guardar
        'logs': 7,            # 7 días
        'stats': 30,          # 30 días
        'errors': 14,         # 14 días
    }
    
    @classmethod
    def should_delete(cls, data_type: str, creation_time: float) -> bool:
        """Verifica si los datos deben eliminarse"""
        retention_days = cls.RETENTION_PERIODS.get(data_type, 0)
        
        if retention_days == 0:
            return True  # Eliminar inmediatamente
        
        age_days = (time.time() - creation_time) / 86400
        return age_days > retention_days
    
    @classmethod
    def cleanup_old_data(cls, data_dir: str):
        """Limpia datos antiguos según política"""
        import os
        
        for data_type, retention_days in cls.RETENTION_PERIODS.items():
            if retention_days == 0:
                continue
            
            type_dir = os.path.join(data_dir, data_type)
            if not os.path.exists(type_dir):
                continue
            
            for filename in os.listdir(type_dir):
                filepath = os.path.join(type_dir, filename)
                creation_time = os.path.getctime(filepath)
                
                if cls.should_delete(data_type, creation_time):
                    os.remove(filepath)
                    print(f"🗑️  Eliminado: {filename}")


# Configuración de privacidad recomendada
PRIVACY_CONFIG = {
    'encryption_enabled': True,
    'save_frames': False,
    'save_detections': False,
    'anonymize_data': True,
    'blur_faces': True,
    'require_consent': True,
    'data_retention_days': 0,
    'secure_transmission': True,
    'local_processing_preferred': True,
}

def apply_privacy_config():
    """Aplica configuración de privacidad"""
    print("\n🔒 CONFIGURACIÓN DE PRIVACIDAD")
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    
    for key, value in PRIVACY_CONFIG.items():
        status = "✅" if value else "❌"
        print(f"{status} {key}: {value}")
    
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n")
