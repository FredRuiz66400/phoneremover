#!/usr/bin/env python3
"""
Gestionnaire de localisation virtuelle
Permet de modifier la localisation GPS d'un appareil iOS
"""

from typing import Optional, Tuple


class VirtualLocationManager:
    """Gestionnaire de localisation virtuelle"""
    
    def __init__(self):
        """Initialise le gestionnaire de localisation"""
        self.current_location: Optional[Tuple[float, float]] = None
    
    def set_location(self, latitude: float, longitude: float, device_id: str) -> bool:
        """
        Définit une nouvelle localisation virtuelle
        
        Args:
            latitude: Latitude en degrés décimaux
            longitude: Longitude en degrés décimaux
            device_id: ID de l'appareil
            
        Returns:
            True si succès, False sinon
        """
        self.current_location = (latitude, longitude)
        print(f"Localisation virtuelle définie: ({latitude}, {longitude})")
        # Ici, on appellerait la fonctionnalité réelle pour modifier la localisation
        return True
    
    def get_location(self) -> Optional[Tuple[float, float]]:
        """Récupère la localisation actuelle"""
        return self.current_location
    
    def reset_location(self, device_id: str) -> bool:
        """Réinitialise la localisation à la position réelle"""
        self.current_location = None
        print("Localisation réinitialisée")
        return True


if __name__ == "__main__":
    manager = VirtualLocationManager()
    print("Gestionnaire de localisation virtuelle initialisé")

