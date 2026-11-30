"""TP01 - Prise en main : moyenne pondérée d'un module."""
MODULE = "Programmation Python"
NOTE_CC = 13.5
NOTE_PROJET = 16.0
NOTE_EXAMEN = 11.0

def main() -> None:
    moyenne = NOTE_CC * 0.2 + NOTE_PROJET * 0.2 + NOTE_EXAMEN * 0.6
    print(f"Module : {MODULE}")
    print(f"Moyenne pondérée : {moyenne:.2f} / 20")
    print("Module validé" if moyenne >= 10 else "Module non validé")

if __name__ == "__main__":
    main()