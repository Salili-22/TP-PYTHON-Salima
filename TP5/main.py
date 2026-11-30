type Article = tuple[str, int, int]  # (nom, prix_unitaire, quantite)

def creer_stock_initial() -> list[Article]:
    """Renvoie un stock d'exemple."""
    return [
        ("Riz 1 kg", 600, 20),
        ("Sucre 1 kg", 850, 12),
        ("Huile 1 L", 1500, 3),
        ("Lait", 500, 2),
        ("Thé", 1000, 15),
        ("Savon", 350, 8),
    ]

def afficher_stock(stock: list[Article]) -> None:
    """Affiche le stock en colonnes alignées."""
    print(f"{'N°':<4}{'Nom':<15}{'Prix':>10}{'Qté':>6}{'Valeur':>12}")
    print("-" * 47)
    for i, (nom, prix, qte) in enumerate(stock, start=1):
        print(f"{i:<4}{nom:<15}{prix:>10}{qte:>6}{prix * qte:>12}")

def valeur_totale(stock: list[Article]) -> int:
    """Renvoie la valeur de tout le stock."""
    return sum(prix * qte for _, prix, qte in stock)

def articles_a_commander(stock: list[Article], seuil: int) -> list[str]:
    """Renvoie les noms des articles dont la quantité est < seuil."""
    return [nom for nom, _, qte in stock if qte < seuil]

def trier_par_valeur(stock: list[Article]) -> list[Article]:
    """Renvoie une nouvelle liste triée par valeur décroissante, sans modifier le stock."""
    return sorted(stock, key=lambda a: a[1] * a[2], reverse=True)

def chercher(stock: list[Article], nom: str) -> int | None:
    """Renvoie la position de l'article (insensible à la casse) ou None."""
    for i, (n, _, _) in enumerate(stock):
        if n.lower() == nom.lower():
            return i
    return None

def ajouter_article(stock: list[Article], article: Article) -> None:
    """Ajoute un article, sauf si un article du même nom existe déjà. Modifie la liste."""
    if chercher(stock, article[0]) is None:
        stock.append(article)
    else:
        print(f"{article[0]} existe déjà.")

def vendre(stock: list[Article], nom: str, quantite: int) -> bool:
    """Diminue la quantité et renvoie True, sinon False. Modifie la liste reçue.
    Un tuple ne se modifiant pas, on remplace le tuple entier par un nouveau tuple."""
    pos = chercher(stock, nom)
    if pos is None:
        return False
    n, prix, qte = stock[pos]
    if quantite > qte:
        return False
    stock[pos] = (n, prix, qte - quantite)
    return True

def main() -> None:
    """Menu principal."""
    stock = creer_stock_initial()
    while True:
        print("\n1. Afficher le stock")
        print("2. Stock trié par valeur")
        print("3. Articles à commander")
        print("4. Enregistrer une vente")
        print("5. Ajouter un article")
        print("0. Quitter")
        choix = input("Votre choix : ").strip()
        match choix:
            case "1":
                afficher_stock(stock)
            case "2":
                afficher_stock(trier_par_valeur(stock))
            case "3":
                print("À commander (seuil 5) :", articles_a_commander(stock, 5))
            case "4":
                nom = input("Article : ").strip()
                qte = int(input("Quantité : "))
                print("Vente enregistrée." if vendre(stock, nom, qte) else "Vente impossible.")
            case "5":
                nom = input("Nom : ").strip()
                prix = int(input("Prix : "))
                qte = int(input("Quantité : "))
                ajouter_article(stock, (nom, prix, qte))
            case "0":
                print("Fin du programme. Jazakoumoullahou Khayran !")
                break
            case _:
                print("Choix invalide.")

if __name__ == "__main__":
    main()