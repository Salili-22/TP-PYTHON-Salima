BOUTIQUE = "ALIMENTATION AL BARAKA"
TAUX_REMISE = 0.05  # 5 % pour les clients fidèles
LARGEUR = 36

def main() -> None:
    """Saisit une vente, calcule et affiche le ticket."""
    client = input("Nom du client : ").strip().title()
    article = input("Nom de l'article : ").strip().upper()
    prix_unitaire = int(input("Prix unitaire (FCFA) : "))
    quantite = int(input("Quantité : "))
    brut = prix_unitaire * quantite
    # // : la remise doit être un nombre entier de francs, on tronque les décimales.
    remise = brut * TAUX_REMISE
    remise = int(brut * TAUX_REMISE)  # équivalent à brut * 5 // 100
    net = brut - remise
    print("=" * LARGEUR)
    print(f"{BOUTIQUE:^{LARGEUR}}")
    print("=" * LARGEUR)
    print(f"Client : {client}")
    print("-" * LARGEUR)
    print(f"Article : {article}")
    print(f"Prix unitaire : {prix_unitaire:,} FCFA".replace(",", " "))
    print(f"Quantité : {quantite}")
    print(f"Montant brut : {brut:,} FCFA".replace(",", " "))
    print(f"Remise (5 %) : {remise:,} FCFA".replace(",", " "))
    print("-" * LARGEUR)
    print(f"NET À PAYER : {net:,} FCFA".replace(",", " "))
    print("=" * LARGEUR)
    print("Jazakoumoullahou Khayran !")

if __name__ == "__main__":
    main()