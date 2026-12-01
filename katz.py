
import numpy as np
from scipy.sparse.linalg import eigs, eigsh


def spektralni_radijus(A, usmjeren=False):
    """Racuna spektralni radijus matrice susjedstva."""

    n = A.shape[0]

    if A.nnz == 0:
        return 0.0

    # Za jako male grafove koristimo obicne matrice
    if n <= 5:
        vrijednosti = np.linalg.eigvals(A.toarray())
        return float(np.max(np.abs(vrijednosti)))

    # Za vece grafove koristimo sparse metode
    if usmjeren:
        vrijednost = eigs(
            A.astype(float),
            k=1,
            which="LM",
            return_eigenvectors=False
        )[0]
    else:
        vrijednost = eigsh(
            A.astype(float),
            k=1,
            which="LM",
            return_eigenvectors=False
        )[0]

    return float(abs(vrijednost))


def katz_centralnost(
    A, alpha, beta=1.0, usmjeren=False,
    tol=1e-10, max_iter=10000, rho=None
):
    """Iterativno racuna Katzovu centralnost svih cvorova."""

    if alpha <= 0 or beta <= 0:
        raise ValueError("Alpha i beta moraju biti pozitivni.")

    A = A.tocsr()

    # Spektralni radijus racunamo samo ako ga nemamo
    if rho is None:
        rho = spektralni_radijus(A, usmjeren)

    if rho > 0 and alpha * rho >= 1:
        raise ValueError(
            f"Alpha mora biti manji od {1 / rho:.6f}"
        )

    n = A.shape[0]

    # Pocetna vrijednost centralnosti svakog cvora
    c = np.full(n, beta, dtype=float)

    # Iterativni izracun
    for _ in range(max_iter):

        novo_c = beta + alpha * (A @ c)

        # Koliko su se centralnosti promijenile?
        razlika = np.max(np.abs(novo_c - c))

        # Zaustavljamo kada se vrijednosti stabiliziraju
        granica = tol * max(1.0, np.max(np.abs(novo_c)))

        if razlika <= granica:
            return novo_c, rho

        c = novo_c

    raise RuntimeError(
        "Katzova centralnost nije konvergirala."
    )
