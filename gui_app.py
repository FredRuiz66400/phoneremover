#!/usr/bin/env python3
"""
Lanceur de l'interface graphique Phone Remover
Se lance automatiquement ou via une icône
"""

import sys
import os
from pathlib import Path

# Ajouter le répertoire au path
sys.path.insert(0, str(Path(__file__).parent))

from gui.main_window import MainWindow


def main():
    """Point d'entrée principal pour l'interface graphique"""
    try:
        app = MainWindow()
        app.run()
    except KeyboardInterrupt:
        print("\nApplication fermée par l'utilisateur")
        sys.exit(0)
    except Exception as e:
        print(f"Erreur lors du lancement: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()

