"""Point d'entrée : python3 main.py [backlog.json] ou python3 main.py --reprendre sauvegarde.json"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))  # le code est dans src/capi

from capi.console import main  # noqa: E402

if __name__ == "__main__":
    try:
        sys.exit(main())
    except (KeyboardInterrupt, EOFError):
        print("\nPartie interrompue.")
        sys.exit(1)
