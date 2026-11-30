SEUIL_REMISE_10 = 50000
TAUX_REMISE_10 = 0.10
SEUIL_REMISE_5 = 20000
TAUX_REMISE_5 = 0.05
LARGEUR = 44

def main() -> None:
    """Saisit les articles en boucle, calcule remise/frais et affiche le récapitulatif."""
    total = 0
    nb_articles = 0
    while True:
        nom = input("Article (vide pour terminer) : ").strip()
        if nom == "":
            break
        prix = int(input("Prix unitaire (FCFA) : "))
        quantite = int(input("Quantité : "))
        if prix <= 0 or quantite <= 0:
            print("Prix et quantité doivent être strictement positifs : article ignoré.")
            continue
        montant = prix * quantite
        total += montant
        nb_articles += 1
        print(f"{nom:<20}{quantite:>5} x {prix:>10,} = {montant:>10,}".replace(",", " "))
    if total >= SEUIL_REMISE_10:
        taux = TAUX_REMISE_10
    elif total >= SEUIL_REMISE_5:
        taux = TAUX_REMISE_5
    else:
        taux = 0.0
    remise = int(total * taux)
    net = total - remise
    # Mode de paiement : on redemande tant que ce n'est pas E, M ou C
    while True:
        mode = input("Mode de paiement (E=espèces, M=mobile, C=crédit) : ").strip().upper()
        if mode in ("E", "M", "C"):
            break
        print("Réponse invalide : tapez E, M ou C.")
    frais = 0
    match mode:
        case "E":
            pass
        case "M":
            frais = net // 100  # 1 %
        case "C":
            print("Montant inscrit au cahier du client.")
    print("-" * LARGEUR)
    print(f"Nombre d'articles : {nb_articles}")
    print(f"Montant brut : {total:,} FCFA".replace(",", " "))
    print(f"Remise : {remise:,} FCFA".replace(",", " "))
    print(f"Frais : {frais:,} FCFA".replace(",", " "))
    print(f"NET À PAYER : {net + frais:,} FCFA".replace(",", " "))

if __name__ == "__main__":
    main()