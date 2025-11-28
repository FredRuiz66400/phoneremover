#!/bin/bash
# Script de démarrage pour Phone Remover

echo "Démarrage de Phone Remover..."
echo ""

# Vérifier Python
if ! command -v python3 &> /dev/null; then
    echo "Erreur: Python 3 n'est pas installé"
    exit 1
fi

# Vérifier les dépendances
if [ ! -f "requirements.txt" ]; then
    echo "Avertissement: requirements.txt non trouvé"
fi

# Créer les dossiers nécessaires
mkdir -p backups logs screenshots files

# Lancer l'application
python3 main.py

