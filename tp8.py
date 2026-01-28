import numpy as np
from scipy.optimize import linprog

def point_de_selle_mixte(A):
   

    m, n = A.shape

    
    c = np.zeros(m + 1)
    c[-1] = -1                          # max v

    A_ub = np.zeros((n, m + 1))
    b_ub = np.zeros(n)

    for j in range(n):
        A_ub[j, :m] = -A[:, j]          # -A^T p
        A_ub[j, m] = 1                  # + v

    A_eq = np.zeros((1, m + 1))
    A_eq[0, :m] = 1
    b_eq = np.array([1])

    bounds = [(0, None)] * m + [(None, None)]

    resA = linprog(
        c,
        A_ub=A_ub,
        b_ub=b_ub,
        A_eq=A_eq,
        b_eq=b_eq,
        bounds=bounds,
        method="highs"
    )

    p = resA.x[:m]
    v = resA.x[m]

  
    c2 = np.zeros(n + 1)
    c2[-1] = 1                          # min v

    A_ub2 = np.zeros((m, n + 1))
    b_ub2 = np.zeros(m)

    for i in range(m):
        A_ub2[i, :n] = A[i, :]
        A_ub2[i, n] = -1

    A_eq2 = np.zeros((1, n + 1))
    A_eq2[0, :n] = 1
    b_eq2 = np.array([1])

    bounds2 = [(0, None)] * n + [(None, None)]

    resB = linprog(
        c2,
        A_ub=A_ub2,
        b_ub=b_ub2,
        A_eq=A_eq2,
        b_eq=b_eq2,
        bounds=bounds2,
        method="highs"
    )

    q = resB.x[:n]
    v2 = resB.x[n]

    # Correction numérique
    if abs(v) < 1e-9:
        v = 0.0

    return p, q, v


A = np.array([
    [ 0, -1,  1],   # Pierre
    [ 1,  0, -1],   # Feuille
    [-1,  1,  0]    # Ciseaux
], dtype=float)

p, q, v = point_de_selle_mixte(A)

print(" JEU PIERRE–FEUILLE–CISEAUX\n")

print("Stratégie mixte optimale du joueur 1 :")
print(f"  Pierre  : {p[0]:.3f}")
print(f"  Feuille : {p[1]:.3f}")
print(f"  Ciseaux : {p[2]:.3f}")

print("\nStratégie mixte optimale du joueur 2 :")
print(f"  Pierre  : {q[0]:.3f}")
print(f"  Feuille : {q[1]:.3f}")
print(f"  Ciseaux : {q[2]:.3f}")

print(f"\nValeur du jeu v = {v:.3f}")
