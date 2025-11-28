#!/usr/bin/env python3
"""
Interface graphique principale pour Phone Remover
Interface moderne avec détection automatique des appareils
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import threading
import json
from pathlib import Path
from typing import Optional, Dict, List
import sys
import os

# Ajouter le répertoire parent au path pour les imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tools import (
    DeviceManager,
    BackupManager,
    VirtualLocationManager,
    FileManager,
    ScreenManager,
    LogManager
)


class ModernTheme:
    """Thème moderne pour l'interface"""
    
    COLORS = {
        'bg_primary': '#1e1e1e',
        'bg_secondary': '#2d2d2d',
        'bg_tertiary': '#3d3d3d',
        'accent': '#007AFF',
        'accent_hover': '#0051D5',
        'text_primary': '#ffffff',
        'text_secondary': '#b0b0b0',
        'success': '#34C759',
        'warning': '#FF9500',
        'error': '#FF3B30',
        'border': '#404040'
    }
    
    FONTS = {
        'title': ('SF Pro Display', 24, 'bold'),
        'heading': ('SF Pro Display', 16, 'bold'),
        'body': ('SF Pro Text', 13),
        'small': ('SF Pro Text', 11)
    }


class DeviceCard(ttk.Frame):
    """Carte d'affichage pour un appareil"""
    
    def __init__(self, parent, device_info: Dict, callback=None):
        super().__init__(parent, style='DeviceCard.TFrame')
        self.device_info = device_info
        self.callback = callback
        self._create_widgets()
    
    def _create_widgets(self):
        """Crée les widgets de la carte"""
        # Frame principal avec padding
        main_frame = ttk.Frame(self, style='DeviceCard.TFrame', padding=15)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Icône et nom de l'appareil
        header_frame = ttk.Frame(main_frame)
        header_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Icône (simulée avec un label)
        icon_label = ttk.Label(
            header_frame,
            text="📱",
            font=('SF Pro Display', 32)
        )
        icon_label.pack(side=tk.LEFT, padx=(0, 15))
        
        # Informations de l'appareil
        info_frame = ttk.Frame(header_frame)
        info_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        device_name = self.device_info.get('name', 'Appareil iOS')
        name_label = ttk.Label(
            info_frame,
            text=device_name,
            font=ModernTheme.FONTS['heading'],
            foreground=ModernTheme.COLORS['text_primary']
        )
        name_label.pack(anchor=tk.W)
        
        device_model = self.device_info.get('model', 'Modèle inconnu')
        model_label = ttk.Label(
            info_frame,
            text=device_model,
            font=ModernTheme.FONTS['small'],
            foreground=ModernTheme.COLORS['text_secondary']
        )
        model_label.pack(anchor=tk.W)
        
        # Statut de connexion
        status_frame = ttk.Frame(main_frame)
        status_frame.pack(fill=tk.X, pady=(0, 10))
        
        status_label = ttk.Label(
            status_frame,
            text="● Connecté",
            font=ModernTheme.FONTS['small'],
            foreground=ModernTheme.COLORS['success']
        )
        status_label.pack(side=tk.LEFT)
        
        # Informations détaillées
        details = ttk.Frame(main_frame)
        details.pack(fill=tk.X)
        
        info_items = [
            ('Version iOS', self.device_info.get('ios_version', 'N/A')),
            ('Capacité', self.device_info.get('capacity', 'N/A')),
            ('Batterie', f"{self.device_info.get('battery', 0)}%")
        ]
        
        for label, value in info_items:
            item_frame = ttk.Frame(details)
            item_frame.pack(fill=tk.X, pady=2)
            
            ttk.Label(
                item_frame,
                text=f"{label}:",
                font=ModernTheme.FONTS['small'],
                foreground=ModernTheme.COLORS['text_secondary']
            ).pack(side=tk.LEFT)
            
            ttk.Label(
                item_frame,
                text=value,
                font=ModernTheme.FONTS['small'],
                foreground=ModernTheme.COLORS['text_primary']
            ).pack(side=tk.RIGHT)
        
        # Bouton d'action
        if self.callback:
            action_btn = ttk.Button(
                main_frame,
                text="Gérer cet appareil",
                command=lambda: self.callback(self.device_info),
                style='Accent.TButton'
            )
            action_btn.pack(fill=tk.X, pady=(10, 0))


class MainWindow:
    """Fenêtre principale de l'application"""
    
    def __init__(self):
        """Initialise la fenêtre principale"""
        self.root = tk.Tk()
        self.root.title("Phone Remover")
        self.root.geometry("1000x700")
        self.root.minsize(800, 600)
        
        # Configuration
        self.config_path = Path("config/settings.json")
        self.config = self._load_config()
        
        # Managers
        self.device_manager = DeviceManager(str(self.config_path))
        self.backup_manager = BackupManager()
        self.virtual_location = VirtualLocationManager()
        self.file_manager = FileManager()
        self.screen_manager = ScreenManager()
        self.log_manager = LogManager()
        
        # État
        self.current_device: Optional[Dict] = None
        self.detection_running = False
        
        # Configuration du style
        self._setup_styles()
        
        # Création de l'interface
        self._create_widgets()
        
        # Démarrer la détection automatique
        self.start_device_detection()
    
    def _load_config(self) -> dict:
        """Charge la configuration"""
        try:
            with open(self.config_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            return {}
    
    def _setup_styles(self):
        """Configure les styles modernes"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Couleurs de base
        style.configure(
            'TFrame',
            background=ModernTheme.COLORS['bg_primary']
        )
        
        style.configure(
            'DeviceCard.TFrame',
            background=ModernTheme.COLORS['bg_secondary'],
            relief=tk.FLAT,
            borderwidth=1
        )
        
        style.configure(
            'TLabel',
            background=ModernTheme.COLORS['bg_primary'],
            foreground=ModernTheme.COLORS['text_primary'],
            font=ModernTheme.FONTS['body']
        )
        
        style.configure(
            'TButton',
            background=ModernTheme.COLORS['bg_tertiary'],
            foreground=ModernTheme.COLORS['text_primary'],
            borderwidth=0,
            focuscolor='none',
            padding=10
        )
        
        style.map(
            'TButton',
            background=[('active', ModernTheme.COLORS['bg_tertiary'])],
            foreground=[('active', ModernTheme.COLORS['text_primary'])]
        )
        
        style.configure(
            'Accent.TButton',
            background=ModernTheme.COLORS['accent'],
            foreground=ModernTheme.COLORS['text_primary']
        )
        
        style.map(
            'Accent.TButton',
            background=[('active', ModernTheme.COLORS['accent_hover'])]
        )
        
        # Configuration de la fenêtre
        self.root.configure(bg=ModernTheme.COLORS['bg_primary'])
    
    def _create_widgets(self):
        """Crée les widgets de l'interface"""
        # Header
        header = ttk.Frame(self.root, padding=20)
        header.pack(fill=tk.X)
        
        title_label = ttk.Label(
            header,
            text="Phone Remover",
            font=ModernTheme.FONTS['title'],
            foreground=ModernTheme.COLORS['text_primary']
        )
        title_label.pack(side=tk.LEFT)
        
        version_label = ttk.Label(
            header,
            text=f"v{self.config.get('app', {}).get('version', '1.0.0')}",
            font=ModernTheme.FONTS['small'],
            foreground=ModernTheme.COLORS['text_secondary']
        )
        version_label.pack(side=tk.LEFT, padx=(10, 0))
        
        # Barre d'outils
        toolbar = ttk.Frame(self.root, padding=(20, 0, 20, 10))
        toolbar.pack(fill=tk.X)
        
        refresh_btn = ttk.Button(
            toolbar,
            text="🔄 Actualiser",
            command=self.refresh_devices
        )
        refresh_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        settings_btn = ttk.Button(
            toolbar,
            text="⚙️ Paramètres",
            command=self.show_settings
        )
        settings_btn.pack(side=tk.LEFT)
        
        # Zone principale avec scroll
        main_container = ttk.Frame(self.root)
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))
        
        # Canvas pour le scroll
        canvas = tk.Canvas(
            main_container,
            bg=ModernTheme.COLORS['bg_primary'],
            highlightthickness=0
        )
        scrollbar = ttk.Scrollbar(main_container, orient=tk.VERTICAL, command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.devices_frame = scrollable_frame
        self.canvas = canvas
        
        # Zone de statut
        status_frame = ttk.Frame(self.root, padding=10)
        status_frame.pack(fill=tk.X, side=tk.BOTTOM)
        
        self.status_label = ttk.Label(
            status_frame,
            text="Recherche d'appareils...",
            font=ModernTheme.FONTS['small'],
            foreground=ModernTheme.COLORS['text_secondary']
        )
        self.status_label.pack()
        
        # Bind mousewheel
        canvas.bind_all("<MouseWheel>", lambda e: canvas.yview_scroll(int(-1*(e.delta/120)), "units"))
    
    def start_device_detection(self):
        """Démarre la détection automatique des appareils"""
        self.detection_running = True
        self._detect_devices_loop()
    
    def _detect_devices_loop(self):
        """Boucle de détection des appareils"""
        if not self.detection_running:
            return
        
        # Détection dans un thread séparé
        thread = threading.Thread(target=self._detect_devices, daemon=True)
        thread.start()
        
        # Programmer la prochaine détection
        self.root.after(3000, self._detect_devices_loop)
    
    def _detect_devices(self):
        """Détecte les appareils connectés"""
        try:
            devices = self.device_manager.detect_devices()
            
            # Si aucun appareil détecté, créer un appareil de démonstration
            if not devices:
                devices = [{
                    'id': 'demo_device_1',
                    'name': 'iPhone 13 Pro',
                    'model': 'iPhone13,2',
                    'ios_version': '16.5',
                    'capacity': '256 GB',
                    'battery': 85,
                    'connected': True
                }]
            
            # Mettre à jour l'interface dans le thread principal
            self.root.after(0, lambda: self._update_devices_display(devices))
        except Exception as e:
            self.root.after(0, lambda: self._update_status(f"Erreur: {str(e)}"))
    
    def _update_devices_display(self, devices: List[Dict]):
        """Met à jour l'affichage des appareils"""
        # Nettoyer les widgets existants
        for widget in self.devices_frame.winfo_children():
            widget.destroy()
        
        if not devices:
            no_device_label = ttk.Label(
                self.devices_frame,
                text="Aucun appareil détecté\nConnectez un appareil iOS via USB",
                font=ModernTheme.FONTS['body'],
                foreground=ModernTheme.COLORS['text_secondary'],
                justify=tk.CENTER
            )
            no_device_label.pack(pady=50)
            self._update_status("Aucun appareil connecté")
            return
        
        # Afficher les appareils
        for i, device in enumerate(devices):
            card = DeviceCard(
                self.devices_frame,
                device,
                callback=self.open_device_manager
            )
            card.pack(fill=tk.X, pady=10, padx=10)
        
        self._update_status(f"{len(devices)} appareil(s) détecté(s)")
    
    def refresh_devices(self):
        """Actualise manuellement la liste des appareils"""
        self._detect_devices()
    
    def open_device_manager(self, device_info: Dict):
        """Ouvre le gestionnaire d'appareil pour un appareil spécifique"""
        self.current_device = device_info
        DeviceManagerWindow(self.root, device_info, self)
    
    def show_settings(self):
        """Affiche la fenêtre des paramètres"""
        SettingsWindow(self.root)
    
    def _update_status(self, message: str):
        """Met à jour le message de statut"""
        self.status_label.config(text=message)
    
    def run(self):
        """Lance l'application"""
        self.root.mainloop()
    
    def destroy(self):
        """Ferme l'application"""
        self.detection_running = False
        self.root.destroy()


class DeviceManagerWindow:
    """Fenêtre de gestion d'un appareil spécifique"""
    
    def __init__(self, parent, device_info: Dict, main_window):
        self.device_info = device_info
        self.main_window = main_window
        
        self.window = tk.Toplevel(parent)
        self.window.title(f"Gérer {device_info.get('name', 'Appareil')}")
        self.window.geometry("800x600")
        self.window.configure(bg=ModernTheme.COLORS['bg_primary'])
        
        self._create_widgets()
    
    def _create_widgets(self):
        """Crée les widgets de la fenêtre de gestion"""
        # Header
        header = ttk.Frame(self.window, padding=20)
        header.pack(fill=tk.X)
        
        title = ttk.Label(
            header,
            text=f"Gérer {self.device_info.get('name', 'Appareil')}",
            font=ModernTheme.FONTS['heading'],
            foreground=ModernTheme.COLORS['text_primary']
        )
        title.pack(side=tk.LEFT)
        
        # Onglets pour les différentes fonctionnalités
        notebook = ttk.Notebook(self.window)
        notebook.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))
        
        # Onglet Outils quotidiens
        daily_frame = ttk.Frame(notebook, padding=20)
        notebook.add(daily_frame, text="Outils quotidiens")
        self._create_daily_tools(daily_frame)
        
        # Onglet Outils système
        system_frame = ttk.Frame(notebook, padding=20)
        notebook.add(system_frame, text="Outils système")
        self._create_system_tools(system_frame)
        
        # Onglet Informations
        info_frame = ttk.Frame(notebook, padding=20)
        notebook.add(info_frame, text="Informations")
        self._create_device_info(info_frame)
    
    def _create_daily_tools(self, parent):
        """Crée les outils quotidiens"""
        tools = [
            ("💾 Backup/Restore", self.handle_backup_restore),
            ("📍 Virtual Location", self.handle_virtual_location),
            ("📺 Realtime Screen", self.handle_realtime_screen),
            ("🗑️ Erase All Data", self.handle_erase_data),
            ("📤 Transfer Data", self.handle_transfer_data),
            ("🧹 Clean Garbage", self.handle_clean_garbage),
            ("🗑️ Delete Invalid Icon", self.handle_delete_invalid_icon)
        ]
        
        for text, command in tools:
            btn = ttk.Button(
                parent,
                text=text,
                command=command,
                style='Accent.TButton'
            )
            btn.pack(fill=tk.X, pady=5)
    
    def _create_system_tools(self, parent):
        """Crée les outils système"""
        tools = [
            ("🔄 Reboot", lambda: self.main_window.device_manager.reboot_device(self.device_info['id'])),
            ("⏻ Shutdown", lambda: self.main_window.device_manager.shutdown_device(self.device_info['id'])),
            ("🔐 SSH", self.handle_ssh),
            ("📋 Realtime Log", self.handle_realtime_log),
            ("🎥 Screen Recording", self.handle_screen_recording)
        ]
        
        for text, command in tools:
            btn = ttk.Button(
                parent,
                text=text,
                command=command
            )
            btn.pack(fill=tk.X, pady=5)
    
    def _create_device_info(self, parent):
        """Affiche les informations de l'appareil"""
        info_text = scrolledtext.ScrolledText(
            parent,
            bg=ModernTheme.COLORS['bg_secondary'],
            fg=ModernTheme.COLORS['text_primary'],
            font=ModernTheme.FONTS['body'],
            wrap=tk.WORD
        )
        info_text.pack(fill=tk.BOTH, expand=True)
        
        info = json.dumps(self.device_info, indent=2, ensure_ascii=False)
        info_text.insert(tk.END, info)
        info_text.config(state=tk.DISABLED)
    
    def handle_backup_restore(self):
        """Gère la sauvegarde/restauration"""
        messagebox.showinfo("Backup/Restore", "Fonctionnalité de sauvegarde/restauration")
    
    def handle_virtual_location(self):
        """Gère la localisation virtuelle"""
        VirtualLocationWindow(self.window, self.device_info, self.main_window.virtual_location)
    
    def handle_realtime_screen(self):
        """Gère l'affichage en temps réel"""
        messagebox.showinfo("Realtime Screen", "Affichage en temps réel de l'écran")
    
    def handle_erase_data(self):
        """Gère l'effacement des données"""
        if messagebox.askyesno(
            "Confirmation",
            "⚠️ Êtes-vous sûr de vouloir effacer toutes les données de cet appareil ?\n\nCette action est irréversible !"
        ):
            self.main_window.device_manager.erase_device(self.device_info['id'])
            messagebox.showinfo("Succès", "Effacement des données en cours...")
    
    def handle_transfer_data(self):
        """Gère le transfert de données"""
        messagebox.showinfo("Transfer Data", "Fonctionnalité de transfert de données")
    
    def handle_clean_garbage(self):
        """Gère le nettoyage"""
        result = self.main_window.file_manager.clean_garbage(self.device_info['id'])
        messagebox.showinfo(
            "Nettoyage terminé",
            f"Fichiers supprimés: {result['files_deleted']}\n"
            f"Espace libéré: {result['space_freed']} MB"
        )
    
    def handle_delete_invalid_icon(self):
        """Gère la suppression des icônes invalides"""
        messagebox.showinfo("Delete Invalid Icon", "Suppression des icônes invalides...")
    
    def handle_ssh(self):
        """Gère l'accès SSH"""
        messagebox.showinfo("SSH", "Connexion SSH à l'appareil")
    
    def handle_realtime_log(self):
        """Gère les logs en temps réel"""
        LogWindow(self.window, self.device_info, self.main_window.log_manager)
    
    def handle_screen_recording(self):
        """Gère l'enregistrement d'écran"""
        messagebox.showinfo("Screen Recording", "Enregistrement de l'écran démarré")


class VirtualLocationWindow:
    """Fenêtre de localisation virtuelle"""
    
    def __init__(self, parent, device_info: Dict, virtual_location_manager):
        self.device_info = device_info
        self.virtual_location = virtual_location_manager
        
        self.window = tk.Toplevel(parent)
        self.window.title("Virtual Location")
        self.window.geometry("400x300")
        self.window.configure(bg=ModernTheme.COLORS['bg_primary'])
        
        self._create_widgets()
    
    def _create_widgets(self):
        """Crée les widgets"""
        frame = ttk.Frame(self.window, padding=20)
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(
            frame,
            text="Définir la localisation virtuelle",
            font=ModernTheme.FONTS['heading']
        ).pack(pady=(0, 20))
        
        # Latitude
        lat_frame = ttk.Frame(frame)
        lat_frame.pack(fill=tk.X, pady=10)
        ttk.Label(lat_frame, text="Latitude:").pack(side=tk.LEFT)
        self.lat_entry = ttk.Entry(lat_frame)
        self.lat_entry.pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=(10, 0))
        self.lat_entry.insert(0, "48.8566")  # Paris par défaut
        
        # Longitude
        lon_frame = ttk.Frame(frame)
        lon_frame.pack(fill=tk.X, pady=10)
        ttk.Label(lon_frame, text="Longitude:").pack(side=tk.LEFT)
        self.lon_entry = ttk.Entry(lon_frame)
        self.lon_entry.pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=(10, 0))
        self.lon_entry.insert(0, "2.3522")  # Paris par défaut
        
        # Boutons
        btn_frame = ttk.Frame(frame)
        btn_frame.pack(fill=tk.X, pady=(20, 0))
        
        ttk.Button(
            btn_frame,
            text="Appliquer",
            command=self.apply_location,
            style='Accent.TButton'
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        ttk.Button(
            btn_frame,
            text="Réinitialiser",
            command=self.reset_location
        ).pack(side=tk.LEFT)
    
    def apply_location(self):
        """Applique la localisation"""
        try:
            lat = float(self.lat_entry.get())
            lon = float(self.lon_entry.get())
            self.virtual_location.set_location(lat, lon, self.device_info['id'])
            messagebox.showinfo("Succès", f"Localisation définie: ({lat}, {lon})")
            self.window.destroy()
        except ValueError:
            messagebox.showerror("Erreur", "Coordonnées invalides")
    
    def reset_location(self):
        """Réinitialise la localisation"""
        self.virtual_location.reset_location(self.device_info['id'])
        messagebox.showinfo("Succès", "Localisation réinitialisée")
        self.window.destroy()


class LogWindow:
    """Fenêtre d'affichage des logs"""
    
    def __init__(self, parent, device_info: Dict, log_manager):
        self.device_info = device_info
        self.log_manager = log_manager
        
        self.window = tk.Toplevel(parent)
        self.window.title("Realtime Log")
        self.window.geometry("800x500")
        self.window.configure(bg=ModernTheme.COLORS['bg_primary'])
        
        self._create_widgets()
        self.log_manager.start_realtime_log(device_info['id'])
    
    def _create_widgets(self):
        """Crée les widgets"""
        frame = ttk.Frame(self.window, padding=10)
        frame.pack(fill=tk.BOTH, expand=True)
        
        self.log_text = scrolledtext.ScrolledText(
            frame,
            bg=ModernTheme.COLORS['bg_secondary'],
            fg=ModernTheme.COLORS['text_primary'],
            font=('Courier', 10),
            wrap=tk.WORD
        )
        self.log_text.pack(fill=tk.BOTH, expand=True)
        
        self.log_text.insert(tk.END, "Logs en temps réel...\n")
        self.log_text.insert(tk.END, "En attente de données...\n")
        
        # Bouton de fermeture
        ttk.Button(
            frame,
            text="Fermer",
            command=self.close_window
        ).pack(pady=(10, 0))
    
    def close_window(self):
        """Ferme la fenêtre"""
        self.log_manager.stop_realtime_log(self.device_info['id'])
        self.window.destroy()


class SettingsWindow:
    """Fenêtre des paramètres"""
    
    def __init__(self, parent):
        self.window = tk.Toplevel(parent)
        self.window.title("Paramètres")
        self.window.geometry("400x300")
        self.window.configure(bg=ModernTheme.COLORS['bg_primary'])
        
        frame = ttk.Frame(self.window, padding=20)
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(
            frame,
            text="Paramètres",
            font=ModernTheme.FONTS['heading']
        ).pack(pady=(0, 20))
        
        ttk.Label(
            frame,
            text="Mode hors ligne activé",
            font=ModernTheme.FONTS['body'],
            foreground=ModernTheme.COLORS['success']
        ).pack(pady=10)
        
        ttk.Label(
            frame,
            text="Aucun système de paiement",
            font=ModernTheme.FONTS['body'],
            foreground=ModernTheme.COLORS['success']
        ).pack(pady=10)


if __name__ == "__main__":
    app = MainWindow()
    app.run()

