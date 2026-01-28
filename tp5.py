import itertools
import numpy as np

def resoudre_systeme(A, b):
    try:
        return np.linalg.solve(A, b)
    except:
        return None

def melange_sur_support(U, support):
    S = len(U)
    k = len(support)
    A = []
    b = []

    # équations U[i]-U[j]=0
    for i, j in itertools.combinations(support, 2):
        A.append(U[i] - U[j])
        b.append(0)

    # somme = 1
    row = np.zeros(S)
    for idx in support:
        row[idx] = 1
    A.append(row)
    b.append(1)

    A = np.vstack(A)
    b = np.array(b, float)

    x = resoudre_systeme(A, b)
    if x is None:
        return None

    if np.any(x < -1e-8):
        return None

    return x


def equilibre_mixte(jeu):
    R = len(jeu)
    C = len(jeu[0])

    # matrices des gains
    U1 = np.array([[jeu[i][j][0] for j in range(C)] for i in range(R)], float)
    U2 = np.array([[jeu[i][j][1] for j in range(C)] for i in range(R)], float)

    solutions = []

    # === FULL MIX ===
    sigma2 = melange_sur_support(U1, list(range(C)))
    sigma1 = melange_sur_support(U2.T, list(range(R)))

    if sigma1 is not None and sigma2 is not None:
        solutions.append({
            "type": "mixte (3x3)",
            "sigma1": sigma1,
            "sigma2": sigma2
        })

    # === SUPPORTS 2x2 ===
    for supp1 in itertools.combinations(range(R), 2):
        for supp2 in itertools.combinations(range(C), 2):

            sigma2 = melange_sur_support(U1, list(supp2))
            sigma1 = melange_sur_support(U2.T, list(supp1))

            if sigma1 is None or sigma2 is None:
                continue

            # vérif déviations J1
            g1 = U1 @ sigma2
            if any(g1[k] > g1[supp1[0]] + 1e-9 for k in range(R) if k not in supp1):
                continue

            # vérif déviations J2
            g2 = sigma1 @ U2
            if any(g2[k] > g2[supp2[0]] + 1e-9 for k in range(C) if k not in supp2):
                continue

            solutions.append({
                "type": "mixte (2x2)",
                "support1": supp1,
                "support2": supp2,
                "sigma1": sigma1,
                "sigma2": sigma2
            })

    # === EQUILIBRES PURS ===
    for i in range(R):
        for j in range(C):
            u1 = U1[i,j]
            u2 = U2[i,j]
            if all(U1[k,j] <= u1 for k in range(R)) and \
               all(U2[i,k] <= u2 for k in range(C)):
                solutions.append({
                    "type": "pur",
                    "sigma1": [1 if k==i else 0 for k in range(R)],
                    "sigma2": [1 if k==j else 0 for k in range(C)],
                    "payoff": (u1, u2)
                })

    return solutions


# === TON JEU ===
jeu = [
    [(4, 3), (5, 1), (6, 2)],
    [(2, 1), (8, 4), (3, 6)],
    [(3, 0), (9, 6), (2, 8)]
]

solutions = equilibre_mixte(jeu)

print("\n=== RÉSULTATS ===")
if len(solutions) == 0:
    print("AUCUN équilibre trouvé.")
else:
    for s in solutions:
        print("\n-------------------------")
        print(s)
