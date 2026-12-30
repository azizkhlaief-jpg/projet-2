"""Lecture et écriture de la collection en JSON."""
import json
from pathlib import Path

FICHIER = Path(__file__).with_name("bibliotheque.json")


def charger():
    """Relit la collection. Renvoie une liste vide si le fichier n'existe pas."""
    if not FICHIER.exists():
        return []
    try:
        donnees = json.loads(FICHIER.read_text(encoding="utf-8"))
        if not isinstance(donnees, list):
            raise ValueError
        return donnees
    except (OSError, ValueError):
        # On garde une copie du fichier abîmé pour ne pas perdre les données
        print("Fichier illisible : une copie est gardée dans bibliotheque.bak")
        FICHIER.replace(FICHIER.with_suffix(".bak"))
        return []


def enregistrer(livres):
    """Renvoie True si l'enregistrement a réussi."""
    try:
        FICHIER.write_text(json.dumps(livres, ensure_ascii=False, indent=2),
                           encoding="utf-8")
        return True
    except OSError:
        print("Erreur : impossible d'enregistrer le fichier.")
        return False
