"""Point d'entrée : python3 main.py [backlog.json] ou python3 main.py --reprendre sauvegarde.json"""
import sys

from capi.console import main

if __name__ == "__main__":
    try:
        sys.exit(main())
    except (KeyboardInterrupt, EOFError):
        print("\nPartie interrompue.")
        sys.exit(1)
