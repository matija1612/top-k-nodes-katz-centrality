
import numpy as np
from scipy.sparse import eye
from scipy.sparse.linalg import eigsh, eigs, spsolve


def spektralni_radijus(A, usmjeren=False):
    n = A.shape[0]

    if A.nnz == 0:
        return 0.0

    if n <= 5:
        M = A.toarray()

        if usmjeren:
            vrijednosti = np.linalg.eigvals(M)
        else:
            vrijednosti = np.linalg.eigvalsh(M)

        return float(np.max(np.abs(vrijednosti)))

    A = A.astype(float)

    if usmjeren:
        vrijednost = eigs(
            A, k=1, which="LM",
            return_eigenvectors=False
        )[0]
    else:
        vrijednost = eigsh(
            A, k=1, which="LA",
            return_eigenvectors=False
        )[0]

    return float(abs(vrijednost))


def katz_centralnost(A, alpha, beta=1.0, usmjeren=False):

    if alpha <= 0 or beta <= 0:
        raise ValueError("Alpha i beta moraju biti pozitivni.")

    rho = spektralni_radijus(A, usmjeren)

    if alpha * rho >= 1:
        granica = 1 / rho
        raise ValueError(
            f"Alpha je prevelik. Mora biti manji od {granica:.6f}."
        )

    n = A.shape[0]

    M = eye(n, format="csr") - alpha * A
    b = beta * np.ones(n)

    c = spsolve(M.tocsr(), b)

    return np.asarray(c), rho
