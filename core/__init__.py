"""
Core modules for the Visual Assistant
"""

from .camera_handler import AdaptiveCameraHandler
from .object_detector import ObjectDetector
from .language_processor import AdaptiveLanguageProcessor
from .audio_feedback import AudioFeedback, ProximityAlertSystem
from .distance_estimator import estimate_distance, CameraCalibrator

__all__ = [
    'AdaptiveCameraHandler',
    'ObjectDetector',
    'AdaptiveLanguageProcessor',
    'AudioFeedback',
    'ProximityAlertSystem',
    'estimate_distance',
    'CameraCalibrator'
]
