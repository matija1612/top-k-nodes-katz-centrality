
import networkx as nx
import matplotlib.pyplot as plt
from pathlib import Path

from ucitavanje import ucitaj_graf
from katz import katz_centralnost
from topk import izdvoji_top_k


# 1. Ucitavamo Karate Club
G, A, oznake = ucitaj_graf("karate")

# 2. Algoritam 1 - Katzova centralnost
c, rho = katz_centralnost(A, alpha=0.1, beta=1.0)

# 3. Algoritam 3 - filtriranje i Top-K
# Unutar njega koristi se i Algoritam 2
top_k, nakon_prvog, kandidati, const, gac = (
    izdvoji_top_k(A, c, k=3)
)

# Pretvaramo indekse u oznake cvorova
prvi = {oznake[i] for i in nakon_prvog}
drugi = {oznake[i] for i in kandidati}
najbolji = {oznake[i] for i in top_k}

# 4. Odredujemo polozaje cvorova
# Seed osigurava isti raspored na svim slikama
pozicije = nx.spring_layout(G, seed=42)

# 5. Pripremamo cetiri prikaza
prikazi = [
    ("1. Pocetna mreza", set(G.nodes()), "#64748b"),
    ("2. Nakon prvog filtra", prvi, "#F59E0B"),
    ("3. Nakon drugog filtra", drugi, "#F59E0B"),
    ("4. Top-3 cvora", najbolji, "#0D9488")
]

fig, osi = plt.subplots(2, 2, figsize=(12, 10))

# 6. Crtamo mrezu za svaki korak
for ax, (naslov, istaknuti, boja) in zip(osi.flat, prikazi):

    # Veze ostaju vidljive
    nx.draw_networkx_edges(
        G, pozicije, ax=ax,
        edge_color="lightgray",
        width=0.8
    )

    # Istaknuti cvorovi su u boji, ostali sivi
    boje = [
        boja if i in istaknuti else "#E5E7EB"
        for i in G.nodes()
    ]

    nx.draw_networkx_nodes(
        G, pozicije, ax=ax,
        node_color=boje,
        node_size=420,
        edgecolors="black",
        linewidths=0.6
    )

    # Oznake cvorova
    nx.draw_networkx_labels(
        G, pozicije, ax=ax,
        font_size=8
    )

    ax.set_title(naslov, fontsize=13)
    ax.axis("off")

# 7. Spremamo sliku
Path("rezultati").mkdir(exist_ok=True)

plt.tight_layout()

plt.savefig(
    "rezultati/karate_koraci.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
