
import matplotlib.pyplot as plt
from pathlib import Path

from ucitavanje import ucitaj_graf
from katz import katz_centralnost, spektralni_radijus
from topk import izdvoji_top_k


# Racunanje intersection similarity distance
def intersection_distance(lista_a, lista_b, k_vrijednosti):

    skup_a = set()
    skup_b = set()

    suma = 0
    rezultati = {}

    for i in range(1, max(k_vrijednosti) + 1):

        skup_a.add(lista_a[i - 1])
        skup_b.add(lista_b[i - 1])

        # Udaljenost dvaju skupova od prvih i cvorova
        zajednicki = len(skup_a & skup_b)
        udaljenost = 1 - zajednicki / i

        suma += udaljenost

        if i in k_vrijednosti:
            rezultati[i] = suma / i

    return [rezultati[k] for k in k_vrijednosti]


# 1. NASE TRI MREZE
mreze = [
    ("Karate Club", "karate", False),
    ("Facebook", "podaci/facebook_combined.txt.gz", False),
    ("Epinions", "podaci/soc-Epinions1.txt.gz", True)
]

plt.rcParams["font.family"] = "serif"

fig, osi = plt.subplots(3, 1, figsize=(7, 11))


# 2. PROLAZIMO KROZ MREZE
for ax, (naziv, putanja, usmjeren) in zip(osi, mreze):

    G, A, oznake = ucitaj_graf(
        putanja, usmjeren=usmjeren
    )

    rho = spektralni_radijus(A, usmjeren)

    if naziv == "Karate Club":
        alpha = 0.1
    else:
        alpha = 0.5 / rho

    # 3. NAS ALGORITAM
    c, _ = katz_centralnost(
        A, alpha, beta=1.0,
        usmjeren=usmjeren, rho=rho
    )

    top_k, nakon_prvog, kandidati, const, gac = (
        izdvoji_top_k(A, c, k=1)
    )

    # Rangiramo sve preostale kandidate
    rang_katz = sorted(
        kandidati,
        key=lambda i: (-c[i], i)
    )

    # 4. DEGREE CENTRALITY
    if usmjeren:
        stupnjevi = dict(G.out_degree())
    else:
        stupnjevi = dict(G.degree())

    rang_degree = sorted(
        range(len(oznake)),
        key=lambda i: (-stupnjevi[oznake[i]], i)
    )

    # 5. RAZLICITE VRIJEDNOSTI K
    moguci_k = [
        1, 2, 3, 5, 10, 20, 50, 100,
        200, 500, 1000, 2000, 3000
    ]

    k_vrijednosti = [
        k for k in moguci_k
        if k <= len(kandidati)
    ]

    if not k_vrijednosti:
        print(f"{naziv}: nema kandidata.")
        continue

    udaljenosti = intersection_distance(
        rang_katz, rang_degree, k_vrijednosti
    )

    print(f"\n=== {naziv} ===")
    print(f"Alpha: {alpha:.6f}")
    print("Broj kandidata:", len(kandidati))

    for k, d in zip(k_vrijednosti, udaljenosti):
        print(f"K = {k:4d}, udaljenost = {d:.4f}")

    # 6. CRTANJE GRAFA
    ax.plot(
        k_vrijednosti,
        udaljenosti,
        color="black",
        linewidth=1,
        marker="o",
        markersize=5,
        markerfacecolor="white",
        markeredgecolor="black"
    )

    ax.set_title(naziv)
    ax.set_xlabel("Number of nodes (K)")
    ax.set_ylabel("Intersection similarity distance")
    
    ax.grid(False)

    if naziv == "Karate Club":
        # Udaljenost je uvijek 0 za prvih 5 cvorova
        ax.set_xticks([1, 2, 3, 4, 5])
        ax.set_ylim(-0.02, 0.15)

    else:
        # Logaritamska X-os bolje prikazuje male i velike K
        ax.set_xscale("log")

        oznake_osi = [
            1, 2, 5, 10, 20, 50,
            100, 200, 500, 1000, 3000
        ]

        oznake_osi = [
            k for k in oznake_osi
            if k <= max(k_vrijednosti)
        ]

        ax.set_xticks(oznake_osi)
        ax.set_xticklabels(
            [str(k) for k in oznake_osi],
            rotation=45,
            fontsize=8
        )

        ax.minorticks_off()
        ax.set_ylim(bottom=0)
          


# 7. SPREMANJE GRAFOVA
Path("rezultati").mkdir(exist_ok=True)

plt.tight_layout(h_pad=2.5)

plt.savefig(
    "rezultati/eksperiment_usporedba.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
