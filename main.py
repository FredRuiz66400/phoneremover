#!/usr/bin/env python3
"""
Application principale Phone Remover
Interface moderne pour la gestion d'appareils iOS
"""

import sys
import json
from pathlib import Path
from tools import (
    DeviceManager,
    BackupManager,
    VirtualLocationManager,
    FileManager,
    ScreenManager,
    LogManager
)


class PhoneRemoverApp:
    """Application principale"""
    
    def __init__(self):
        """Initialise l'application"""
        self.config_path = Path("config/settings.json")
        self.config = self._load_config()
        self.device_manager = DeviceManager(str(self.config_path))
        self.backup_manager = BackupManager()
        self.virtual_location = VirtualLocationManager()
        self.file_manager = FileManager()
        self.screen_manager = ScreenManager()
        self.log_manager = LogManager()
    
    def _load_config(self) -> dict:
        """Charge la configuration"""
        try:
            with open(self.config_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"Configuration non trouvée: {self.config_path}")
            return {}
    
    def display_menu(self):
        """Affiche le menu principal"""
        print("\n" + "="*50)
        print("  Phone Remover - Gestionnaire iOS")
        print("="*50)
        print("\nOutils quotidiens:")
        for i, tool in enumerate(self.config.get('features', {}).get('dailyTools', []), 1):
            if tool.get('enabled'):
                print(f"  {i}. {tool['name']}")
        
        print("\nOutils système:")
        for i, tool in enumerate(self.config.get('features', {}).get('systemTools', []), 1):
            if tool.get('enabled'):
                print(f"  {i+7}. {tool['name']}")
        
        print("\n  0. Quitter")
        print("="*50)
    
    def run(self):
        """Lance l'application"""
        print("Bienvenue dans Phone Remover!")
        print("Version:", self.config.get('app', {}).get('version', '1.0.0'))
        
        if not self.config.get('network', {}).get('enabled'):
            print("\n⚠️  Mode hors ligne - Fonctionnalités réseau désactivées")
        
        if not self.config.get('payment', {}).get('enabled'):
            print("✅ Aucun système de paiement - Toutes les fonctionnalités sont gratuites")
        
        while True:
            self.display_menu()
            choice = input("\nVotre choix: ").strip()
            
            if choice == '0':
                print("Au revoir!")
                break
            elif choice in ['1', '2', '3', '4', '5', '6', '7']:
                self._handle_daily_tool(choice)
            elif choice in ['8', '9', '10', '11', '12']:
                self._handle_system_tool(choice)
            else:
                print("Choix invalide. Veuillez réessayer.")
    
    def _handle_daily_tool(self, choice: str):
        """Gère les outils quotidiens"""
        tool_map = {
            '1': self._handle_backup_restore,
            '2': self._handle_virtual_location,
            '3': self._handle_realtime_screen,
            '4': self._handle_erase_data,
            '5': self._handle_transfer_data,
            '6': self._handle_clean_garbage,
            '7': self._handle_delete_invalid_icon
        }
        
        handler = tool_map.get(choice)
        if handler:
            handler()
    
    def _handle_backup_restore(self):
        """Gère la sauvegarde/restauration"""
        print("\n=== Backup/Restore ===")
        print("1. Créer une sauvegarde")
        print("2. Restaurer une sauvegarde")
        print("3. Lister les sauvegardes")
        sub_choice = input("Choix: ").strip()
        
        if sub_choice == '1':
            device_id = input("ID de l'appareil: ").strip()
            self.backup_manager.create_backup(device_id)
        elif sub_choice == '2':
            backups = self.backup_manager.list_backups()
            for i, backup in enumerate(backups, 1):
                print(f"{i}. {backup['name']}")
            # Logique de restauration...
        elif sub_choice == '3':
            backups = self.backup_manager.list_backups()
            for backup in backups:
                print(f"- {backup['name']}")
    
    def _handle_virtual_location(self):
        """Gère la localisation virtuelle"""
        print("\n=== Virtual Location ===")
        try:
            lat = float(input("Latitude: "))
            lon = float(input("Longitude: "))
            device_id = input("ID de l'appareil: ").strip()
            self.virtual_location.set_location(lat, lon, device_id)
        except ValueError:
            print("Erreur: Coordonnées invalides")
    
    def _handle_realtime_screen(self):
        """Gère l'affichage en temps réel"""
        print("\n=== Realtime Screen ===")
        device_id = input("ID de l'appareil: ").strip()
        self.screen_manager.start_realtime_screen(device_id)
        input("Appuyez sur Entrée pour arrêter...")
        self.screen_manager.stop_realtime_screen(device_id)
    
    def _handle_erase_data(self):
        """Gère l'effacement des données"""
        print("\n=== Erase All Data ===")
        device_id = input("ID de l'appareil: ").strip()
        confirm = input("⚠️  Confirmer l'effacement (oui/non): ").strip().lower()
        if confirm == 'oui':
            self.device_manager.erase_device(device_id)
        else:
            print("Opération annulée")
    
    def _handle_transfer_data(self):
        """Gère le transfert de données"""
        print("\n=== Transfer Data ===")
        print("Fonctionnalité en développement...")
    
    def _handle_clean_garbage(self):
        """Gère le nettoyage des fichiers"""
        print("\n=== Clean Garbage ===")
        device_id = input("ID de l'appareil: ").strip()
        result = self.file_manager.clean_garbage(device_id)
        print(f"Fichiers supprimés: {result['files_deleted']}")
        print(f"Espace libéré: {result['space_freed']} MB")
    
    def _handle_delete_invalid_icon(self):
        """Gère la suppression des icônes invalides"""
        print("\n=== Delete Invalid Icon ===")
        device_id = input("ID de l'appareil: ").strip()
        print("Suppression des icônes invalides...")
        # Logique de suppression...
    
    def _handle_system_tool(self, choice: str):
        """Gère les outils système"""
        tool_map = {
            '8': self._handle_reboot,
            '9': self._handle_shutdown,
            '10': self._handle_ssh,
            '11': self._handle_realtime_log,
            '12': self._handle_screen_recording
        }
        
        handler = tool_map.get(choice)
        if handler:
            handler()
    
    def _handle_reboot(self):
        """Gère le redémarrage"""
        print("\n=== Reboot iDevice ===")
        device_id = input("ID de l'appareil: ").strip()
        self.device_manager.reboot_device(device_id)
    
    def _handle_shutdown(self):
        """Gère l'arrêt"""
        print("\n=== Turn Off iDevice ===")
        device_id = input("ID de l'appareil: ").strip()
        self.device_manager.shutdown_device(device_id)
    
    def _handle_ssh(self):
        """Gère l'accès SSH"""
        print("\n=== SSH ===")
        device_id = input("ID de l'appareil: ").strip()
        print("Connexion SSH...")
        # Logique SSH...
    
    def _handle_realtime_log(self):
        """Gère les logs en temps réel"""
        print("\n=== Realtime Log ===")
        device_id = input("ID de l'appareil: ").strip()
        self.log_manager.start_realtime_log(device_id)
        input("Appuyez sur Entrée pour arrêter...")
        self.log_manager.stop_realtime_log(device_id)
    
    def _handle_screen_recording(self):
        """Gère l'enregistrement d'écran"""
        print("\n=== Screen Recording ===")
        device_id = input("ID de l'appareil: ").strip()
        self.screen_manager.start_recording(device_id)
        input("Appuyez sur Entrée pour arrêter l'enregistrement...")
        output = self.screen_manager.stop_recording(device_id)
        print(f"Enregistrement sauvegardé: {output}")


if __name__ == "__main__":
    app = PhoneRemoverApp()
    try:
        app.run()
    except KeyboardInterrupt:
        print("\n\nInterruption par l'utilisateur. Au revoir!")
        sys.exit(0)

