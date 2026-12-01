
import networkx as nx
from scipy.sparse import csr_matrix
from pathlib import Path


def ucitaj_graf(izvor, usmjeren=False, separator=None):

    # 1. Ucitavanje grafa
    if izvor == "karate":
        G = nx.karate_club_graph()

    else:
        putanja = Path(izvor)

        if not putanja.is_file():
            raise FileNotFoundError(
                f"Datoteka ne postoji: {izvor}"
            )

        # Odredujemo je li graf usmjeren
        if usmjeren:
            tip_grafa = nx.DiGraph()
        else:
            tip_grafa = nx.Graph()

        # Ucitavamo veze iz datoteke
        G = nx.read_edgelist(
            putanja,
            create_using=tip_grafa,
            delimiter=separator,
            comments="#",
            nodetype=str,
            data=False
        )

    if G.number_of_nodes() == 0:
        raise ValueError("Graf nema cvorova.")

    # 2. Spremamo originalne oznake cvorova
    oznake = list(G.nodes())

    # 3. Izrada neutezane matrice susjedstva
    A = nx.to_scipy_sparse_array(
        G,
        nodelist=oznake,
        format="csr",
        dtype=float,
        weight=None
    )

    A = csr_matrix(A)

    # 4. Vracamo graf, matricu i oznake
    return G, A, oznake
