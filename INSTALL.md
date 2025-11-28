# Guide d'installation

## Prérequis

- Python 3.7 ou supérieur
- tkinter (pour l'interface graphique)

## Installation de tkinter

### macOS
tkinter est généralement inclus avec Python. Si ce n'est pas le cas :
```bash
brew install python-tk
```

### Linux (Ubuntu/Debian)
```bash
sudo apt-get update
sudo apt-get install python3-tk
```

### Linux (Fedora)
```bash
sudo dnf install python3-tkinter
```

### Linux (Arch)
```bash
sudo pacman -S tk
```

### Windows
tkinter est généralement inclus avec Python. Si ce n'est pas le cas, réinstallez Python avec l'option "tcl/tk" activée.

## Vérification de l'installation

Vérifiez que tkinter est disponible :
```bash
python3 -c "import tkinter; print('tkinter OK')"
```

Si vous obtenez une erreur, suivez les instructions ci-dessus pour votre système.

## Installation des dépendances optionnelles

Pour une détection réelle d'appareils iOS :
```bash
# macOS
brew install libimobiledevice

# Linux (Ubuntu/Debian)
sudo apt-get install libimobiledevice6

# Puis installer la bibliothèque Python
pip install pymobiledevice3
```

## Lancement

Une fois installé, lancez l'interface graphique :
```bash
./launch_gui.sh
```

ou

```bash
python3 gui_app.py
```

