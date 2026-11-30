SEUIL_REMISE_10 = 50000  # à partir de ce montant : 10 %
SEUIL_REMISE_5 = 10000   # à partir de ce montant : 5 %, sinon 0 %
# Frais par mode : E = espèces, M = mobile money, C = carte (à vérifier ch. 3)
FRAIS = {"E": 0, "M": 100, "C": 200}

def calculer_taux_remise(montant: int) -> float:
    """Renvoie 0.10, 0.05 ou 0 selon le montant."""
    if montant >= SEUIL_REMISE_10:
        return 0.10
    if montant >= SEUIL_REMISE_5:
        return 0.05
    return 0.0

def calculer_remise(montant: int) -> int:
    """Renvoie la remise en francs."""
    return int(montant * calculer_taux_remise(montant))

def calculer_frais(net: int, mode: str) -> int:
    """Renvoie les frais selon le mode de paiement."""
    return FRAIS[mode]

def formater_montant(montant: int) -> str:
    """Renvoie le montant avec une espace entre les milliers, suivi de FCFA."""
    return f"{montant:,}".replace(",", " ") + " FCFA"

def saisir_entier_positif(message: str) -> int:
    """Redemande tant que l'entier saisi n'est pas strictement positif."""
    while True:
        valeur = int(input(message))
        if valeur > 0:
            return valeur
        print("Le nombre doit être strictement positif.")

def saisir_mode_paiement() -> str:
    """Renvoie 'E', 'M' ou 'C'."""
    while True:
        mode = input("Mode de paiement (E=espèces, M=mobile, C=carte) : ").strip().upper()
        if mode in ("E", "M", "C"):
            return mode
        print("Choix invalide : tapez E, M ou C.")

def afficher_ligne(article: str, quantite: int, prix_unitaire: int) -> None:
    """Affiche une ligne alignée du ticket."""
    total = quantite * prix_unitaire
    print(f"{article:<20}{quantite:>5} x {prix_unitaire:>10,} = {total:>10,}".replace(",", " "))

def afficher_recapitulatif(brut: int, remise: int, net: int, frais: int) -> None:
    """Affiche le bas du ticket."""
    print("-" * 44)
    print(f"Montant brut : {formater_montant(brut)}")
    print(f"Remise : {formater_montant(remise)}")
    print(f"Net à payer : {formater_montant(net)}")
    print(f"Frais : {formater_montant(frais)}")
    print(f"TOTAL : {formater_montant(net + frais)}")

def main() -> None:
    """Enchaîne saisie, calculs et affichage du ticket."""
    print("=== Caisse ===")
    article = input("Article : ").strip()
    quantite = saisir_entier_positif("Quantité : ")
    prix = saisir_entier_positif("Prix unitaire (FCFA) : ")
    brut = quantite * prix
    remise = calculer_remise(brut)
    net = brut - remise
    mode = saisir_mode_paiement()
    frais = calculer_frais(net, mode)
    afficher_ligne(article, quantite, prix)
    afficher_recapitulatif(brut, remise, net, frais)

if __name__ == "__main__":
    main()