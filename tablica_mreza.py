
import csv
from pathlib import Path
from ucitavanje import ucitaj_graf


# Mreze koje koristimo u eksperimentima
mreze = [
    ("Karate Club", "karate", False),
    ("Facebook", "podaci/facebook_combined.txt.gz", False),
    ("Epinions", "podaci/soc-Epinions1.txt.gz", True)
]

rezultati = []

# Ucitavamo svaku mrezu i prikupljamo osnovne podatke
for naziv, putanja, usmjeren in mreze:

    G, A, oznake = ucitaj_graf(
        putanja,
        usmjeren=usmjeren
    )

    rezultati.append({
        "Mreza": naziv,
        "Vrsta": "Usmjeren" if usmjeren else "Neusmjeren",
        "Broj cvorova": G.number_of_nodes(),
        "Broj veza": G.number_of_edges()
    })


# Ispis tablice u terminalu
print("\n=== NETWORK DATASET SUMMARY ===\n")

print(f"{'Mreza':<15} {'Vrsta':<15} {'Cvorovi':>10} {'Veze':>10}")

for red in rezultati:
    print(
        f"{red['Mreza']:<15} "
        f"{red['Vrsta']:<15} "
        f"{red['Broj cvorova']:>10} "
        f"{red['Broj veza']:>10}"
    )


# Spremanje tablice u CSV datoteku
Path("rezultati").mkdir(exist_ok=True)

with open(
    "rezultati/tablica_mreza.csv",
    "w",
    newline="",
    encoding="utf-8"
) as datoteka:

    writer = csv.DictWriter(
        datoteka,
        fieldnames=["Mreza", "Vrsta", "Broj cvorova", "Broj veza"]
    )

    writer.writeheader()
    writer.writerows(rezultati)

print("\nTablica je spremljena u rezultati/tablica_mreza.csv")
