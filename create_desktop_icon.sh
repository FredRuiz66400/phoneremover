#!/bin/bash
# Script pour créer une icône de bureau sur Linux/macOS

APP_NAME="Phone Remover"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ICON_PATH="$SCRIPT_DIR/icon.png"
EXEC_PATH="$SCRIPT_DIR/gui_app.py"

# Créer l'icône si elle n'existe pas (placeholder)
if [ ! -f "$ICON_PATH" ]; then
    echo "Création d'une icône placeholder..."
    # Vous pouvez remplacer par une vraie icône plus tard
    touch "$ICON_PATH"
fi

# Linux - Créer un fichier .desktop
if [ "$(uname)" = "Linux" ]; then
    DESKTOP_FILE="$HOME/.local/share/applications/phoneremover.desktop"
    
    mkdir -p "$(dirname "$DESKTOP_FILE")"
    
    cat > "$DESKTOP_FILE" << EOF
[Desktop Entry]
Version=1.0
Type=Application
Name=$APP_NAME
Comment=Outil moderne de gestion iOS
Exec=python3 "$EXEC_PATH"
Icon=$ICON_PATH
Terminal=false
Categories=Utility;System;
EOF
    
    chmod +x "$DESKTOP_FILE"
    echo "Icône créée: $DESKTOP_FILE"
    echo "Vous pouvez maintenant lancer l'application depuis le menu des applications"
fi

# macOS - Créer un .app (nécessite platypus ou créer manuellement)
if [ "$(uname)" = "Darwin" ]; then
    echo "Pour macOS, vous pouvez:"
    echo "1. Utiliser Automator pour créer une application"
    echo "2. Utiliser: ./launch_gui.sh"
    echo "3. Créer un alias dans le Dock"
fi

echo ""
echo "Pour lancer l'application:"
echo "  ./launch_gui.sh"
echo "  ou"
echo "  python3 gui_app.py"

