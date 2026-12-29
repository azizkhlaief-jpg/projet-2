"""Programme principal : menu de la bibliothèque."""
from api import ErreurAPI, chercher_livres
from stockage import charger, enregistrer


def afficher(livres):
    if not livres:
        print("Aucun livre.")
    for numero, livre in enumerate(livres, start=1):
        print(f"{numero}. {livre.get('titre')} - {livre.get('auteurs')} ({livre.get('annee')})")


def ajouter(collection):
    texte = input("Titre ou auteur à chercher : ").strip()
    if not texte:
        print("Saisie vide.")
        return
    try:
        resultats = chercher_livres(texte)
    except ErreurAPI as erreur:
        print(erreur)
        return
    if not resultats:
        print("Livre introuvable.")
        return

    afficher(resultats)
    choix = input("Numéro à ajouter (0 pour annuler) : ").strip()
    try:
        numero = int(choix)
    except ValueError:
        print("Saisie invalide : tapez un numéro.")
        return
    if numero == 0:
        return
    if not 1 <= numero <= len(resultats):
        print("Numéro hors de la liste.")
        return

    livre = resultats[numero - 1]
    if any(l.get("id") == livre["id"] for l in collection):
        print("Ce livre est déjà dans la collection.")
        return
    collection.append(livre)
    if enregistrer(collection):
        print("Livre ajouté.")


def rechercher(collection):
    mot = input("Mot à chercher dans la collection : ").strip().lower()
    if not mot:
        print("Saisie vide.")
        return
    trouves = [l for l in collection
               if mot in f"{l.get('titre')} {l.get('auteurs')}".lower()]
    afficher(trouves)
    print(f"{len(trouves)} résultat(s).")


def main():
    collection = charger()
    while True:
        print("\n1. Afficher  2. Ajouter  3. Rechercher  4. Quitter")
        choix = input("Votre choix : ").strip()
        if choix == "1":
            afficher(collection)
            print(f"Total : {len(collection)} livre(s).")
        elif choix == "2":
            ajouter(collection)
        elif choix == "3":
            rechercher(collection)
        elif choix == "4":
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nAu revoir !")
