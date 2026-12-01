
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

from ucitavanje import ucitaj_graf


# 1. Mreze koje analiziramo
mreze = [
    ("Karate Club", "karate", False),
    ("Facebook", "podaci/facebook_combined.txt.gz", False),
    ("Epinions", "podaci/soc-Epinions1.txt.gz", True)
]

# Stil slican histogramima iz clanka
plt.rcParams["font.family"] = "serif"

fig, osi = plt.subplots(3, 1, figsize=(8, 11))


# 2. Prolazimo kroz sve tri mreze
for ax, (naziv, putanja, usmjeren) in zip(osi, mreze):

    G, A, oznake = ucitaj_graf(
        putanja,
        usmjeren=usmjeren
    )

    # 3. Racunamo stupanj svakog cvora
    if usmjeren:
        stupnjevi = [d for _, d in G.out_degree()]
    else:
        stupnjevi = [d for _, d in G.degree()]

    print(f"\n=== {naziv.upper()} ===")
    print("Broj cvorova:", len(stupnjevi))
    print("Najmanji stupanj:", min(stupnjevi))
    print("Najveci stupanj:", max(stupnjevi))

    # 4. Crtamo histogram
    if naziv == "Karate Club":

        # Za malu mrezu prikazujemo svaki stupanj
        bins = np.arange(
            -0.5, max(stupnjevi) + 1.5, 1
        )

    else:

        # Za velike mreze prikazujemo stupnjeve 0-299
        # u skupinama sirine 5
        bins = np.arange(0, 305, 5)

        izvan_prikaza = sum(
            d >= 300 for d in stupnjevi
        )

        print(
            "Cvorova sa stupnjem >= 300:",
            izvan_prikaza
        )

    ax.hist(
        stupnjevi,
        bins=bins,
        color="#4935A8",
        edgecolor="black",
        linewidth=0.3,
        rwidth=0.95
    )

    ax.set_title(naziv, fontsize=13)
    ax.set_xlabel("Degree centrality")
    ax.set_ylabel("No. of nodes")
    ax.grid(False)

    if naziv != "Karate Club":
        ax.set_xlim(0, 300)


# 5. Spremamo sliku
Path("rezultati").mkdir(exist_ok=True)

plt.tight_layout(h_pad=2.5)

plt.savefig(
    "rezultati/eksperiment_degree.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
