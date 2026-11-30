type Vente = tuple[str, str, str, int, int]  # (jour, client, article, quantite, prix_unitaire)

def creer_ventes() -> list[Vente]:
    """Renvoie les ventes de la semaine."""
    return [
        ("lundi", "Oumarou", "riz", 5, 600), ("lundi", "Mariama", "sucre", 2, 850),
        ("mardi", "Oumarou", "huile", 1, 1500), ("mardi", "Farida", "riz", 10, 600),
        ("mercredi", "Mariama", "riz", 3, 600), ("mercredi", "Oumarou", "sucre", 4, 850),
        ("jeudi", "Hamza", "lait", 6, 500), ("jeudi", "Farida", "huile", 2, 1500),
        ("vendredi", "Oumarou", "lait", 2, 500), ("vendredi", "Mariama", "huile", 1, 1500),
    ]

def chiffre_par_article(ventes: list[Vente]) -> dict[str, int]:
    """Renvoie le montant total vendu pour chaque article."""
    resultat: dict[str, int] = {}
    for _, _, article, qte, prix in ventes:
        resultat[article] = resultat.get(article, 0) + qte * prix
    return resultat

def chiffre_par_client(ventes: list[Vente]) -> dict[str, int]:
    """Renvoie le montant total dépensé par chaque client."""
    resultat: dict[str, int] = {}
    for _, client, _, qte, prix in ventes:
        resultat[client] = resultat.get(client, 0) + qte * prix
    return resultat

def articles_par_client(ventes: list[Vente]) -> dict[str, list[str]]:
    """Renvoie, pour chaque client, la liste sans doublon et triée des articles achetés."""
    groupes: dict[str, set[str]] = {}
    for _, client, article, _, _ in ventes:
        groupes.setdefault(client, set()).add(article)
    return {client: sorted(articles) for client, articles in groupes.items()}

def clients_du_jour(ventes: list[Vente], jour: str) -> set[str]:
    """Renvoie l'ensemble des clients venus ce jour-là."""
    return {client for j, client, _, _, _ in ventes if j == jour}

def clients_fideles(ventes: list[Vente], jours: list[str]) -> set[str]:
    """Renvoie les clients venus chacun des jours de la liste (intersection)."""
    if not jours:
        return set()
    resultat = clients_du_jour(ventes, jours[0])
    for jour in jours[1:]:
        resultat = resultat & clients_du_jour(ventes, jour)
    return resultat

def meilleur_client(ventes: list[Vente]) -> str:
    """Renvoie le nom du client qui a le plus dépensé."""
    chiffres = chiffre_par_client(ventes)
    return max(chiffres, key=lambda client: chiffres[client])

def main() -> None:
    """Affiche les résultats, proprement présentés."""
    ventes = creer_ventes()
    # Compréhensions (Partie C) : en une seule chacune
    grosses_ventes = [v for v in ventes if v[3] * v[4] > 3000]
    articles_vendus = {article for _, _, article, _, _ in ventes}
    prix_par_article = {article: prix for _, _, article, _, prix in ventes}
    print("Ventes > 3 000 FCFA :", grosses_ventes)
    print("Articles vendus :", sorted(articles_vendus))
    print("Prix par article :", prix_par_article)
    print("\nChiffre d'affaires par article (du plus élevé au plus faible) :")
    for article, montant in sorted(chiffre_par_article(ventes).items(), key=lambda x: x[1], reverse=True):
        print(f"  {article:<10}{montant:>10,} FCFA".replace(",", " "))
    mc = meilleur_client(ventes)
    print(f"\nMeilleur client : {mc} ({chiffre_par_client(ventes)[mc]:,} FCFA)".replace(",", " "))
    print("\nArticles achetés par chaque client :")
    for client, articles in articles_par_client(ventes).items():
        print(f"  {client} : {', '.join(articles)}")
    print("\nClients venus lundi, mardi ET mercredi :", sorted(clients_fideles(ventes, ["lundi", "mardi", "mercredi"])))

if __name__ == "__main__":
    main()