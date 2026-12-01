
import csv
from pathlib import Path
import matplotlib.pyplot as plt

from ucitavanje import ucitaj_graf
from katz import katz_centralnost, spektralni_radijus
from topk import izdvoji_top_k


# 1. MREZE KOJE TESTIRAMO
mreze = [
    ("Karate Club", "karate", False),
    ("Facebook", "podaci/facebook_combined.txt.gz", False),
    ("Epinions", "podaci/soc-Epinions1.txt.gz", True)
]

# Razlicite vrijednosti alpha u odnosu na 1/rho
faktori = [0.01, 0.20, 0.35, 0.50, 0.65, 0.80, 0.90]
beta = 1.0

# Ovdje spremamo rezultate za CSV tablicu
rezultati = []

# Pripremamo tri grafa, jedan ispod drugoga
fig, osi = plt.subplots(3, 1, figsize=(7, 11))


# 2. PROLAZIMO KROZ SVE TRI MREZE
for ax, (naziv, putanja, usmjeren) in zip(osi, mreze):

    print(f"\n=== {naziv.upper()} ===", flush=True)

    G, A, oznake = ucitaj_graf(
        putanja,
        usmjeren=usmjeren
    )

    n = G.number_of_nodes()

    # Spektralni radijus racunamo samo jednom
    rho = spektralni_radijus(A, usmjeren)

    print("Broj cvorova:", n)
    print(f"Spektralni radijus: {rho:.6f}")

    # Pripremamo vrijednosti alpha za ovu mrezu
    alpha_vrijednosti = [f / rho for f in faktori]

    # Broj kandidata nakon oba filtra
    broj_kandidata = []

    # 3. MIJENJAMO ALPHA
    for alpha in alpha_vrijednosti:

        # Algoritam 1 - Katzova centralnost
        c, _ = katz_centralnost(
            A,
            alpha,
            beta,
            usmjeren=usmjeren,
            rho=rho
        )

        # Algoritam 3 (koji koristi i Algoritam 2)
        top_k, nakon_prvog, kandidati, const, gac = (
            izdvoji_top_k(A, c, k=3)
        )

        prvi = len(nakon_prvog)
        drugi = len(kandidati)

        smanjenje = (1 - drugi / n) * 100

        broj_kandidata.append(drugi)

        # Ispis rezultata
        print(f"\nAlpha = {alpha:.6f}")
        print("Nakon prvog filtra:", prvi)
        print("Nakon drugog filtra:", drugi)
        print(f"Smanjenje: {smanjenje:.2f}%", flush=True)

        # Spremamo rezultate za tablicu
        rezultati.append([
            naziv,
            alpha,
            n,
            prvi,
            drugi,
            round(smanjenje, 2)
        ])

    # 4. CRTAMO GRAF ZA TRENUTNU MREZU
    ax.plot(
        alpha_vrijednosti,
        broj_kandidata,
        color="black",
        linewidth=1,
        marker="o",
        markersize=5,
        markerfacecolor="white",
        markeredgecolor="black"
    )

    ax.set_title(naziv)
    ax.set_xlabel("alpha values")
    ax.set_ylabel("number of nodes in search space")

    
    ax.grid(False)
    ax.ticklabel_format(
        axis="x",
        style="plain",
        useOffset=False
    )


# 5. SPREMAMO GRAFOVE I TABLICU
Path("rezultati").mkdir(exist_ok=True)

plt.rcParams["font.family"] = "serif"

plt.tight_layout()

plt.savefig(
    "rezultati/eksperiment_alpha.png",
    dpi=300,
    bbox_inches="tight"
)

# Spremanje rezultata u CSV
with open(
    "rezultati/eksperiment_alpha.csv",
    "w",
    newline="",
    encoding="utf-8-sig"
) as datoteka:

    writer = csv.writer(datoteka, delimiter=";")

    writer.writerow([
        "Mreza",
        "Alpha",
        "Pocetni broj cvorova",
        "Nakon prvog filtra",
        "Nakon drugog filtra",
        "Smanjenje (%)"
    ])

    writer.writerows(rezultati)

print("\nRezultati su spremljeni u mapu rezultati.")

plt.show()
