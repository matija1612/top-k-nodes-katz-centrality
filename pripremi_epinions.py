
import networkx as nx
from pathlib import Path

# Ulazna i izlazna datoteka
ulaz = Path("podaci/soc-Epinions1.txt.gz")
izlaz = Path("podaci/epinions_podgraf.txt")

if not ulaz.exists():
    raise FileNotFoundError(f"Nedostaje datoteka: {ulaz}")

# Ucitavanje usmjerenog grafa
G = nx.read_edgelist(
    ulaz,
    create_using=nx.DiGraph(),
    nodetype=str,
    comments="#",
    data=False
)

print("ORIGINALNA EPINIONS MREZA")
print("Broj cvorova:", G.number_of_nodes())
print("Broj veza:", G.number_of_edges())

# Odabiremo 1247 cvorova s najvecim ukupnim stupnjem
broj_cvorova = 1247

rangirani = sorted(
    G.nodes(),
    key=lambda i: (-G.degree(i), i)
)

odabrani = rangirani[:broj_cvorova]

# Zadrzavamo veze izmedu odabranih cvorova
podgraf = G.subgraph(odabrani).copy()

# Spremanje podgrafa
nx.write_edgelist(
    podgraf,
    izlaz,
    data=False
)

print("\nNAS EPINIONS PODGRAF")
print("Broj cvorova:", podgraf.number_of_nodes())
print("Broj veza:", podgraf.number_of_edges())
print("Usmjeren:", podgraf.is_directed())
print("Spremljeno u:", izlaz)
