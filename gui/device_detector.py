#!/usr/bin/env python3
"""
Détecteur d'appareils avec monitoring automatique
Peut être utilisé pour lancer l'interface automatiquement
"""

import time
import threading
from typing import Callable, List, Dict
from tools import DeviceManager


class DeviceDetector:
    """Détecteur d'appareils avec callback automatique"""
    
    def __init__(self, on_device_connected: Callable = None, on_device_disconnected: Callable = None):
        """
        Initialise le détecteur
        
        Args:
            on_device_connected: Callback appelé quand un appareil est connecté
            on_device_disconnected: Callback appelé quand un appareil est déconnecté
        """
        self.device_manager = DeviceManager()
        self.on_device_connected = on_device_connected
        self.on_device_disconnected = on_device_disconnected
        self.previous_devices: List[str] = []
        self.running = False
        self.thread: threading.Thread = None
    
    def start_monitoring(self, interval: float = 2.0):
        """
        Démarre le monitoring des appareils
        
        Args:
            interval: Intervalle de vérification en secondes
        """
        if self.running:
            return
        
        self.running = True
        self.thread = threading.Thread(target=self._monitor_loop, args=(interval,), daemon=True)
        self.thread.start()
    
    def stop_monitoring(self):
        """Arrête le monitoring"""
        self.running = False
        if self.thread:
            self.thread.join(timeout=1.0)
    
    def _monitor_loop(self, interval: float):
        """Boucle de monitoring"""
        while self.running:
            try:
                devices = self.device_manager.detect_devices()
                current_device_ids = [d.get('id') for d in devices if d.get('id')]
                
                # Détecter les nouveaux appareils
                new_devices = [d for d in devices if d.get('id') not in self.previous_devices]
                for device in new_devices:
                    if self.on_device_connected:
                        self.on_device_connected(device)
                
                # Détecter les appareils déconnectés
                disconnected_ids = [did for did in self.previous_devices if did not in current_device_ids]
                for device_id in disconnected_ids:
                    if self.on_device_disconnected:
                        self.on_device_disconnected(device_id)
                
                self.previous_devices = current_device_ids
                
            except Exception as e:
                print(f"Erreur lors de la détection: {e}")
            
            time.sleep(interval)
    
    def get_current_devices(self) -> List[Dict]:
        """Récupère la liste actuelle des appareils"""
        return self.device_manager.detect_devices()


if __name__ == "__main__":
    def on_connect(device):
        print(f"Appareil connecté: {device.get('name', 'Inconnu')}")
        # Ici, on pourrait lancer automatiquement l'interface
        # import subprocess
        # subprocess.Popen(['python3', 'gui_app.py'])
    
    def on_disconnect(device_id):
        print(f"Appareil déconnecté: {device_id}")
    
    detector = DeviceDetector(on_connect, on_disconnect)
    detector.start_monitoring()
    
    print("Monitoring des appareils démarré. Appuyez sur Ctrl+C pour arrêter.")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        detector.stop_monitoring()
        print("Monitoring arrêté.")

