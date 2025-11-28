#!/bin/bash
# Script de lancement de l'interface graphique

echo "Lancement de Phone Remover (Interface Graphique)..."
echo ""

# Vérifier Python
if ! command -v python3 &> /dev/null; then
    echo "Erreur: Python 3 n'est pas installé"
    exit 1
fi

# Créer les dossiers nécessaires
mkdir -p backups logs screenshots files

# Lancer l'interface graphique
python3 gui_app.py

