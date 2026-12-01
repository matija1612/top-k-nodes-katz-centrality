

from ucitavanje import ucitaj_graf
from katz import katz_centralnost, spektralni_radijus
from topk import izdvoji_top_k


def main():

    print("=== TOP-K NAJVAZNIJIH CVOROVA ===")

    # 1. ODABIR GRAFA
    izvor = input(
        "\nUnesi 'karate' ili putanju do grafa [karate]: "
    ).strip() or "karate"

    if izvor.lower() == "karate":
        izvor = "karate"
        usmjeren = False
        separator = None

    else:
        odgovor = input(
            "Je li graf usmjeren? (da/ne): "
        ).strip().lower()

        usmjeren = (odgovor == "da")

        separator = input(
            "Separator [Enter=razmak, ili upisi ,]: "
        ).strip() or None

    # 2. UCITAVANJE GRAFA
    G, A, oznake = ucitaj_graf(
        izvor,
        usmjeren=usmjeren,
        separator=separator
    )

    print("\n--- PODACI O MREZI ---")
    print("Broj cvorova:", G.number_of_nodes())
    print("Broj veza:", G.number_of_edges())
    print("Usmjeren graf:", G.is_directed())

    # 3. ODABIR PARAMETARA
    rho = spektralni_radijus(A, usmjeren)

    print(f"\nSpektralni radijus: {rho:.6f}")

    if rho > 0:
        print(f"Alpha mora biti manji od {1/rho:.6f}")

    # Pocetna vrijednost alpha
    if izvor == "karate":
        alpha_default = 0.1
    elif rho > 0:
        alpha_default = 0.5 / rho
    else:
        alpha_default = 0.1

    unos = input(
        f"Unesi alpha [Enter={alpha_default:.6f}]: "
    ).strip()
    alpha = float(unos) if unos else alpha_default

    unos = input("Unesi beta [Enter=1]: ").strip()
    beta = float(unos) if unos else 1.0

    unos = input("Unesi K [Enter=3]: ").strip()
    k = int(unos) if unos else 3

    # 4. ALGORITAM 1 - KATZOVA CENTRALNOST
    c, rho = katz_centralnost(
        A,
        alpha,
        beta,
        usmjeren=usmjeren,
        rho=rho
    )

    # 5. ALGORITAM 3 - FILTRIRANJE I TOP-K
    # Algoritam 3 automatski poziva Algoritam 2
    top_k, nakon_prvog, kandidati, const, gac = (
        izdvoji_top_k(A, c, k)
    )

    # 6. REZULTATI
    print("\n=== REZULTATI ===")

    print(f"Alpha: {alpha:.6f}")
    print(f"Beta: {beta:.2f}")
    print(f"K: {k}")

    print(f"\nGlobalni prosjek (GAC): {gac:.6f}")
    print(f"Prag prvog filtra (Const): {const:.6f}")

    print("\nPocetni broj cvorova:", len(c))
    print("Nakon prvog filtra:", len(nakon_prvog))
    print("Nakon drugog filtra:", len(kandidati))

    smanjenje = (1 - len(kandidati) / len(c)) * 100

    print(f"Smanjenje prostora: {smanjenje:.2f}%")

    # 7. ISPIS TOP-K CVOROVA
    if len(top_k) < k:
        print(
            f"\nNapomena: Ostalo je samo {len(top_k)} "
            f"kandidata od trazenih {k}."
        )

    print(f"\nTOP {len(top_k)} CVOROVA:")

    for rang, i in enumerate(top_k, start=1):
        print(
            f"{rang}. Cvor {oznake[i]} "
            f"- Katz centralnost: {c[i]:.6f}"
        )


if __name__ == "__main__":
    main()
