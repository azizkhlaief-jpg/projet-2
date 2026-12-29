"""Accès à l'API Open Library (gratuite, sans clé)."""
import json
from urllib.parse import urlencode
from urllib.request import Request, urlopen

URL = "https://openlibrary.org/search.json"


class ErreurAPI(Exception):
    """Erreur de réseau ou réponse illisible."""


def chercher_livres(texte):
    """Renvoie une liste de 5 livres au maximum."""
    parametres = urlencode({"q": texte, "limit": 5,
                            "fields": "key,title,author_name,first_publish_year"})
    requete = Request(f"{URL}?{parametres}", headers={"User-Agent": "ProjetDS2"})
    try:
        with urlopen(requete, timeout=10) as reponse:
            donnees = json.load(reponse)
    except (OSError, ValueError) as erreur:
        raise ErreurAPI("Impossible de contacter Open Library. Vérifiez la connexion.") from erreur

    livres = []
    for doc in donnees.get("docs", []):
        livres.append({
            "id": doc.get("key", ""),
            "titre": doc.get("title", "Sans titre"),
            "auteurs": ", ".join(doc.get("author_name", ["Inconnu"])),
            "annee": doc.get("first_publish_year", "?"),
        })
    return livres
