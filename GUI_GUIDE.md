# Guide de l'Interface Graphique

## Lancement de l'interface

### Méthode 1 : Script de lancement (recommandé)
```bash
./launch_gui.sh
```

### Méthode 2 : Directement avec Python
```bash
python3 gui_app.py
```

### Méthode 3 : Créer une icône de bureau
```bash
./create_desktop_icon.sh
```

## Fonctionnalités de l'interface

### Écran principal

L'interface se lance automatiquement et affiche :

1. **Header** : Titre de l'application et version
2. **Barre d'outils** :
   - 🔄 **Actualiser** : Actualise manuellement la liste des appareils
   - ⚙️ **Paramètres** : Ouvre la fenêtre des paramètres
3. **Zone des appareils** : Affiche les cartes des appareils connectés
4. **Barre de statut** : Affiche le statut de la détection

### Détection automatique

L'interface détecte automatiquement les appareils iOS connectés toutes les 3 secondes. Quand un appareil est détecté, une carte apparaît avec :
- Icône de l'appareil
- Nom et modèle
- Statut de connexion
- Informations (version iOS, capacité, batterie)
- Bouton "Gérer cet appareil"

### Gestion d'un appareil

En cliquant sur "Gérer cet appareil", une nouvelle fenêtre s'ouvre avec 3 onglets :

#### Onglet "Outils quotidiens"
- 💾 **Backup/Restore** : Sauvegarde et restauration
- 📍 **Virtual Location** : Modification de la localisation GPS
- 📺 **Realtime Screen** : Affichage en temps réel de l'écran
- 🗑️ **Erase All Data** : Effacement complet des données
- 📤 **Transfer Data** : Transfert de données
- 🧹 **Clean Garbage** : Nettoyage des fichiers
- 🗑️ **Delete Invalid Icon** : Suppression des icônes invalides

#### Onglet "Outils système"
- 🔄 **Reboot** : Redémarrage de l'appareil
- ⏻ **Shutdown** : Arrêt de l'appareil
- 🔐 **SSH** : Accès SSH
- 📋 **Realtime Log** : Logs en temps réel
- 🎥 **Screen Recording** : Enregistrement d'écran

#### Onglet "Informations"
Affiche toutes les informations détaillées de l'appareil au format JSON.

## Fenêtres spéciales

### Virtual Location
Permet de définir une localisation GPS virtuelle :
- Saisir la latitude et longitude
- Bouton "Appliquer" pour définir la localisation
- Bouton "Réinitialiser" pour revenir à la localisation réelle

### Realtime Log
Affiche les logs système en temps réel dans une fenêtre dédiée avec défilement automatique.

## Thème et design

L'interface utilise un thème sombre moderne avec :
- Couleurs sombres pour un confort visuel
- Accent bleu pour les actions principales
- Typographie moderne (SF Pro)
- Cartes d'appareils avec bordures arrondies
- Animations et transitions fluides

## Détection automatique au démarrage

Pour lancer automatiquement l'interface lors de la connexion d'un appareil, vous pouvez utiliser le détecteur :

```python
from gui.device_detector import DeviceDetector

def on_device_connected(device):
    # Lancer l'interface automatiquement
    import subprocess
    subprocess.Popen(['python3', 'gui_app.py'])

detector = DeviceDetector(on_device_connected=on_device_connected)
detector.start_monitoring()
```

## Personnalisation

### Modifier les couleurs
Éditez `gui/main_window.py` et modifiez la classe `ModernTheme` :

```python
class ModernTheme:
    COLORS = {
        'bg_primary': '#1e1e1e',  # Couleur de fond principale
        'accent': '#007AFF',       # Couleur d'accent
        # ...
    }
```

### Modifier les polices
Modifiez également dans `ModernTheme` :

```python
FONTS = {
    'title': ('SF Pro Display', 24, 'bold'),
    'heading': ('SF Pro Display', 16, 'bold'),
    # ...
}
```

## Dépannage

### L'interface ne se lance pas
1. Vérifiez que Python 3 est installé : `python3 --version`
2. Vérifiez que tkinter est installé :
   - Ubuntu/Debian : `sudo apt-get install python3-tk`
   - macOS : Généralement inclus
   - Windows : Généralement inclus

### Aucun appareil détecté
- Vérifiez que l'appareil est bien connecté via USB
- Vérifiez que l'appareil est déverrouillé
- Autorisez l'ordinateur sur l'appareil si demandé
- Pour une détection réelle, installez `libimobiledevice`

### L'interface est lente
- Réduisez la fréquence de détection dans `main_window.py`
- Modifiez l'intervalle dans `start_device_detection()`

