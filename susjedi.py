
def centralnosti_susjeda(A, c, i):
    """
    Pronalazi susjede cvora i
    i njihove Katzove centralnosti.
    """

    # Dohvacamo indekse neposrednih susjeda
    pocetak = A.indptr[i]
    kraj = A.indptr[i + 1]

    indeksi_susjeda = A.indices[pocetak:kraj]

    # Spremamo susjede i njihove centralnosti
    susjedi = []

    for j in indeksi_susjeda:
        if j != i:
            susjedi.append((int(j), float(c[j])))

    return susjedi
