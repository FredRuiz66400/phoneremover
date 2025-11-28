# Phone Remover - Outil de gestion iOS moderne

Outil simplifié et moderne pour la gestion d'appareils iOS, sans fonctionnalités de paiement ou de connexion réseau.

## Fonctionnalités principales

### Outils quotidiens
- **Backup/Restore** : Sauvegarde et restauration de données
- **VirtualLocation** : Modification de localisation virtuelle
- **Realtime Screen** : Affichage en temps réel de l'écran
- **Erase All Data** : Effacement complet des données
- **Transfer Data** : Transfert de données entre appareils
- **Clean Garbage** : Nettoyage des fichiers inutiles
- **Delete Invalid Icon** : Suppression des icônes invalides

### Outils système
- **Reboot iDevice** : Redémarrage de l'appareil
- **Turn Off iDevice** : Arrêt de l'appareil
- **SSH** : Accès SSH à l'appareil
- **Realtime Log** : Affichage des logs en temps réel
- **Screen Recording** : Enregistrement de l'écran

## Structure du projet

```
phoneremover/
├── README.md
├── config/
│   └── settings.json
├── tools/
│   └── (outils essentiels)
└── files/
    └── (fichiers de ressources)
```

## Installation

1. Cloner ou télécharger le projet
2. Installer Python 3.7 ou supérieur
3. (Optionnel) Installer les dépendances : `pip install -r requirements.txt`
4. Lancer l'application : `python3 main.py` ou `./run.sh`

## Utilisation

L'outil fonctionne de manière autonome, sans connexion réseau ni système de paiement.

### Démarrage rapide

#### Interface graphique (recommandé)
```bash
# Méthode 1 : Script de lancement GUI
./launch_gui.sh

# Méthode 2 : Directement avec Python
python3 gui_app.py
```

#### Interface en ligne de commande
```bash
# Méthode 1 : Script de démarrage
./run.sh

# Méthode 2 : Directement avec Python
python3 main.py
```

> 💡 **L'interface graphique se lance automatiquement** lors de la connexion d'un appareil ou peut être lancée manuellement via l'icône/script.

### Fonctionnalités disponibles

#### Outils quotidiens
1. **Backup/Restore** : Sauvegarde et restauration complète des données
2. **Virtual Location** : Modification de la localisation GPS
3. **Realtime Screen** : Affichage en temps réel de l'écran de l'appareil
4. **Erase All Data** : Effacement complet et sécurisé des données
5. **Transfer Data** : Transfert de données entre appareils
6. **Clean Garbage** : Nettoyage des fichiers inutiles
7. **Delete Invalid Icon** : Suppression des icônes d'applications invalides

#### Outils système
8. **Reboot iDevice** : Redémarrage de l'appareil
9. **Turn Off iDevice** : Arrêt complet de l'appareil
10. **SSH** : Accès SSH à l'appareil
11. **Realtime Log** : Affichage des logs système en temps réel
12. **Screen Recording** : Enregistrement vidéo de l'écran

## Structure du projet

```
phoneremover/
├── main.py                 # Application CLI principale
├── gui_app.py              # Lanceur de l'interface graphique
├── config/
│   └── settings.json       # Configuration de l'application
├── gui/                    # Interface graphique
│   ├── main_window.py     # Fenêtre principale
│   └── device_detector.py # Détecteur d'appareils
├── tools/                  # Modules de fonctionnalités
│   ├── device_manager.py  # Gestion des appareils
│   ├── file_manager.py    # Gestion des fichiers
│   ├── screen_manager.py  # Gestion de l'écran
│   ├── log_manager.py     # Gestion des logs
│   └── virtual_location.py # Localisation virtuelle
├── files/                  # Fichiers de ressources
├── backups/               # Sauvegardes (créé automatiquement)
├── logs/                   # Logs (créé automatiquement)
└── screenshots/           # Captures d'écran (créé automatiquement)
```

## Caractéristiques

✅ **Interface graphique moderne** : Interface visuelle intuitive et contemporaine  
✅ **Détection automatique** : Détecte automatiquement les appareils connectés  
✅ **Sans connexion réseau** : Fonctionne entièrement hors ligne  
✅ **Sans paiement** : Toutes les fonctionnalités sont gratuites  
✅ **Moderne** : Code Python propre et maintenable  
✅ **Modulaire** : Architecture extensible et organisée  
✅ **Lancement automatique** : Peut se lancer automatiquement à la connexion d'un appareil  

## Développement

Le projet est structuré de manière modulaire pour faciliter l'ajout de nouvelles fonctionnalités. Chaque gestionnaire est indépendant et peut être étendu facilement.

## Notes

- **tkinter** : L'interface graphique nécessite tkinter. Si non disponible :
  - macOS : Généralement inclus avec Python
  - Linux : `sudo apt-get install python3-tk` (Ubuntu/Debian)
  - Windows : Généralement inclus avec Python
- Pour une utilisation complète avec détection réelle d'appareils iOS, installer `libimobiledevice`
- Les fonctionnalités sont actuellement des placeholders - à implémenter selon les besoins
- Le projet est conçu pour être extensible et personnalisable

## Documentation

- [Guide de l'interface graphique](GUI_GUIDE.md) : Documentation complète de l'interface GUI
- [Changelog](CHANGELOG.md) : Historique des modifications

