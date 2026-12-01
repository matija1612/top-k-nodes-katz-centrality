
import numpy as np
from susjedi import centralnosti_susjeda


# Lokalna prosjecna Katzova centralnost
def izracunaj_lac(A, c, i):

    # Dohvacamo susjede cvora i
    susjedi = centralnosti_susjeda(A, c, i)

    # Zbroj centralnosti cvora i njegovih susjeda
    zbroj = c[i]

    for j, centralnost in susjedi:
        zbroj += centralnost

    # Prosjek centralnosti
    lac = zbroj / (len(susjedi) + 1)

    return float(lac)


# Algoritam 3 - filtriranje i odabir Top-K
def izdvoji_top_k(A, c, k, const=None):

    if k < 1:
        raise ValueError("K mora biti veci od 0.")

    # Globalna prosjecna centralnost svih cvorova
    gac = float(np.mean(c))

    # Prag prvog filtra
    # Ako korisnik nije zadao prag, koristimo onaj iz clanka
    if const is None:
        const = gac + float(np.std(c))

    # PRVI FILTAR
    nakon_prvog = []

    for i in range(len(c)):
        if c[i] >= const:
            nakon_prvog.append(i)

    # DRUGI FILTAR
    kandidati = []

    for i in nakon_prvog:

        lac = izracunaj_lac(A, c, i)

        if lac >= gac:
            kandidati.append(i)

    # Odabir K najboljih od preostalih kandidata
    rangirani = sorted(
        kandidati,
        key=lambda i: c[i],
        reverse=True
    )

    top_k = rangirani[:k]

    return top_k, nakon_prvog, kandidati, const, gac
